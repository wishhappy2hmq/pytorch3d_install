# 🚀 PyTorch & PyTorch3D Installation Guide for NVIDIA RTX 50 Series

> **适用硬件**: NVIDIA GeForce RTX 5070 Ti / 5080 / 5090 (Blackwell Architecture)
> **核心要求**: CUDA >= 12.8
> **操作系统**: Windows (Tested on Win11 x64) / Python 3.10

## ⚠️ 核心背景 (Critical Context)

RTX 50 系列显卡采用 **SM120** 架构，**必须使用 CUDA 12.8 或更高版本**。
目前（2025年），官方稳定版 PyTorch (Stable) 可能尚未默认支持 CUDA 12.8。因此，**不能**直接使用简单的 `pip install torch`，否则会自动安装旧版 CUDA (如 11.8/12.1)，导致无法识别显卡。

必须严格按照以下版本组合进行安装：

| Component             | Version      | Note                               |
| :-------------------- | :----------- | :--------------------------------- |
| **Python**      | 3.10         | 推荐版本                           |
| **CUDA**        | 12.8         | **必须** (向下不兼容 RTX 50) |
| **PyTorch**     | 2.7.0+cu128  | Preview/Nightly 版本               |
| **TorchVision** | 0.22.0+cu128 | **必须严格匹配** Torch 版本  |
| **PyTorch3D**   | 0.7.9        | 需对应 pt2.7.0+cu128 编译          |

---

## 🛠️ 安装步骤 (Installation Steps)

### 1. 创建环境

建议使用 Conda 管理环境，避免污染系统 Python。

```bash
conda create -n py3d python=3.10
conda activate py3d
```

### 2. 安装 PyTorch (CUDA 12.8)

我们需要从 PyTorch 的 cu128 专用源下载。

**方法 A (在线安装 - 推荐):**

```bash
pip install torch==2.7.0+cu128 --index-url https://download.pytorch.org/whl/cu128
```

**方法 B (离线 WHL 安装):**
如果有下载好的 `torch-2.7.0+cu128-cp310-cp310-win_amd64.whl`：

```bash
pip install torch-2.7.0+cu128-cp310-cp310-win_amd64.whl
```

### 3. 安装 TorchVision (关键步骤!)

🚨 **这是最容易报错的一步。** 必须确保安装的是 cu128 版本，且不能让 pip 自动卸载重装 Torch。

**黄金指令 (使用 --no-deps):**

```bash
pip install torchvision==0.22.0+cu128 --index-url https://download.pytorch.org/whl/cu128 --no-deps
```

**注意**: 如果不加 `--no-deps`，pip 可能会因为依赖检查失败而卸载你的 Torch 2.7，转而去下载旧版 Torch，导致环境崩溃。

### 4. 安装 PyTorch3D

由于 PyTorch 2.7 是开发版，官方 PyTorch3D 还没有对应的 release，通常需要使用第三方编译好的 Wheel 包或源码编译。

在以下网站搜索对应版本的pytorch3d **(一定要安装对应自己环境的版本)**

[https://miropsota.github.io/torch_packages_builder/pytorch3d/](https://miropsota.github.io/torch_packages_builder/pytorch3d/)

**安装指令:**

```bash
# 假设你已经获取了适配 pt2.7+cu128 的 whl 包
pip install pytorch3d-0.7.9+pt2.7.0cu128-cp310-cp310-win_amd64.whl
```

**依赖安装:**
PyTorch3D 还需要 iopath, fvcore 等，通常 pip 会自动补全，或者手动安装：

```bash
pip install fvcore iopath
```

---

## ✅ 验证安装 (Verification)

运行以下 Python 脚本，确保 CUDA 核心、Vision 算子和 3D 渲染全部正常。

```python
import torch
import torchvision
import pytorch3d
from pytorch3d.utils import ico_sphere

print("="*40)
print(f"📦 PyTorch:   {torch.__version__}")
print(f"📦 Vision:    {torchvision.__version__}")
print(f"📦 PyTorch3D: {pytorch3d.__version__}")
print(f"📦 CUDA:      {torch.version.cuda}")
print("-" * 40)

# 1. GPU Check
if torch.cuda.is_available():
    print(f"✅ GPU Detected: {torch.cuda.get_device_name(0)}")
else:
    print("❌ GPU NOT Detected")

# 2. Vision Operator Check (NMS)
try:
    boxes = torch.tensor([[0., 0., 10., 10.]]).cuda()
    scores = torch.tensor([0.9]).cuda()
    torchvision.ops.nms(boxes, scores, 0.5)
    print("✅ TorchVision Ops (C++ Extension): OK")
except Exception as e:
    print(f"❌ TorchVision Error: {e}")

# 3. PyTorch3D Check
try:
    mesh = ico_sphere(level=0, device=torch.device("cuda:0"))
    print(f"✅ PyTorch3D Mesh (CUDA): OK, Verts={mesh.verts_list()[0].shape[0]}")
except Exception as e:
    print(f"❌ PyTorch3D Error: {e}")
print("="*40)
```

---

## ❓ 常见问题 (Troubleshooting)

### Q1: `RuntimeError: operator torchvision::nms does not exist`

**原因**: TorchVision 和 PyTorch 版本不匹配，或者 CUDA 版本混用（例如 Torch 用了 cu128，Vision 用了 cu124）。

**解决**: 卸载 Vision (`pip uninstall torchvision`)，严格按照步骤 3 重新安装 0.22.0+cu128。

### Q2: `pip install` 提示找不到 torch 2.7.0+cu128

**原因**: 官方源更新可能滞后，或者该版本被归档。

**解决**: 访问 https://download.pytorch.org/whl/cu128 手动查找当前可用的版本。如果 2.7.0 已下架，可能需要升级到 2.7.1，并对应升级 Vision 到 0.22.1。

### Q3: 为什么不直接用 `pip install torchvision`?

**原因**: 默认源通常只有稳定版（如 cu121 或 cu124），它会把你的 Torch 2.7 (cu128) 认为是"不兼容的开发版"并强制卸载，导致你失去对 RTX 50 系显卡的支持。

---

## 🎉 下一步建议

既然环境已经配好，建议你立即备份这个 Conda 环境，或者把 `whl` 文件存好。这种 bleeding-edge（前沿）版本的环境非常容易因为一次误操作升级而损坏。

### 备份 Conda 环境

```bash
# 导出环境配置
conda env export > py3d_environment.yml

# 未来恢复环境
conda env create -f py3d_environment.yml
```

### 克隆环境

```bash
conda create --name py3d_backup --clone py3d
```

祝你的 RTX 5070 Ti 炼丹愉快！
