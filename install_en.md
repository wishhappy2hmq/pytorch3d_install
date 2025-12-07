# 🚀 PyTorch & PyTorch3D Installation Guide for NVIDIA RTX 50 Series

> **Target Hardware**: NVIDIA GeForce RTX 5070 Ti / 5080 / 5090 (Blackwell Architecture)
> **Core Requirement**: CUDA >= 12.8
> **Operating System**: Windows (Tested on Win11 x64) / Python 3.10

## ⚠️ Critical Context

RTX 50 series GPUs use the **SM120 architecture** and **require CUDA 12.8 or higher**. As of 2025, the official stable PyTorch releases may not support CUDA 12.8 by default. Therefore, you **cannot** use simple commands like `pip install torch`, as it will automatically install older CUDA versions (like 11.8/12.1), resulting in GPU not being recognized.

You must strictly follow the version combination below:

| Component | Version | Note |
| :--- | :--- | :--- |
| **Python** | 3.10 | Recommended |
| **CUDA** | 12.8 | **Required** (Not backward compatible with RTX 50) |
| **PyTorch** | 2.7.0+cu128 | Preview/Nightly version |
| **TorchVision** | 0.22.0+cu128 | **Must strictly match** Torch version |
| **PyTorch3D** | 0.7.9 | Requires pt2.7.0+cu128 compatible build |

---

## 🛠️ Installation Steps

### 1. Create Environment
It's recommended to use Conda to manage environments and avoid polluting your system Python.

```bash
conda create -n py3d python=3.10
conda activate py3d
```

### 2. Install PyTorch (CUDA 12.8)
We need to download from PyTorch's cu128 dedicated source.

**Method A (Online Installation - Recommended):**

```bash
pip install torch==2.7.0+cu128 --index-url https://download.pytorch.org/whl/cu128
```

**Method B (Offline WHL Installation):**
If you have downloaded `torch-2.7.0+cu128-cp310-cp310-win_amd64.whl`:

```bash
pip install torch-2.7.0+cu128-cp310-cp310-win_amd64.whl
```

### 3. Install TorchVision (Critical Step!)
🚨 **This is the most error-prone step.** You must ensure the cu128 version is installed and prevent pip from automatically uninstalling and reinstalling Torch.

**Golden Command (using --no-deps):**

```bash
pip install torchvision==0.22.0+cu128 --index-url https://download.pytorch.org/whl/cu128 --no-deps
```

**Note**: Without `--no-deps`, pip may fail dependency checks and uninstall your Torch 2.7, then download an older version, causing environment collapse.

### 4. Install PyTorch3D
Since PyTorch 2.7 is a development version, the official PyTorch3D doesn't have a corresponding release yet. You typically need to use third-party compiled Wheel packages or build from source.

Search for the corresponding version of PyTorch3D on the following website **(make sure to install the version matching your environment)**:

[https://miropsota.github.io/torch_packages_builder/pytorch3d/](https://miropsota.github.io/torch_packages_builder/pytorch3d/)

**Installation Command:**

```bash
# Assuming you've obtained a whl package compatible with pt2.7+cu128
pip install pytorch3d-0.7.9+pt2.7.0cu128-cp310-cp310-win_amd64.whl
```

**Dependency Installation:**
PyTorch3D also requires iopath, fvcore, etc. Usually pip will install them automatically, or you can install manually:

```bash
pip install fvcore iopath
```

---

## ✅ Verification

Run the following Python script to ensure CUDA core, Vision operators, and 3D rendering all work properly.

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

## ❓ Troubleshooting

### Q1: `RuntimeError: operator torchvision::nms does not exist`

**Cause**: TorchVision and PyTorch version mismatch, or mixed CUDA versions (e.g., Torch uses cu128, Vision uses cu124).

**Solution**: Uninstall Vision (`pip uninstall torchvision`), then strictly follow step 3 to reinstall 0.22.0+cu128.

### Q2: `pip install` cannot find torch 2.7.0+cu128

**Cause**: Official source may be lagging or the version has been archived.

**Solution**: Visit https://download.pytorch.org/whl/cu128 to manually find the currently available version. If 2.7.0 is removed, you may need to upgrade to 2.7.1 and correspondingly upgrade Vision to 0.22.1.

### Q3: Why not just use `pip install torchvision`?

**Cause**: The default source usually only has stable versions (like cu121 or cu124). It will treat your Torch 2.7 (cu128) as an "incompatible development version" and forcefully uninstall it, causing you to lose RTX 50 series GPU support.

---

## 🎉 Next Steps

Now that your environment is set up, it's strongly recommended to back up this Conda environment or save the `whl` files. This bleeding-edge version environment can easily break from an accidental upgrade.

### Backup Conda Environment

```bash
# Export environment configuration
conda env export > py3d_environment.yml

# Restore environment in the future
conda env create -f py3d_environment.yml
```

### Clone Environment

```bash
conda create --name py3d_backup --clone py3d
```

Happy training with your RTX 5070 Ti!
