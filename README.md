# PyTorch3D Installation Guide for RTX 50 Series

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![CUDA](https://img.shields.io/badge/CUDA-12.8-green.svg)](https://developer.nvidia.com/cuda-toolkit)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.7.0+cu128-red.svg)](https://pytorch.org/)

A comprehensive guide for installing PyTorch, TorchVision, and PyTorch3D on NVIDIA RTX 50 series GPUs (Blackwell Architecture) with CUDA 12.8 support.

## 📖 Documentation

- **[中文安装指南](install.md)** - Chinese Installation Guide
- **[English Installation Guide](install_en.md)** - English Installation Guide

## 🎯 Target Hardware

- NVIDIA GeForce RTX 5070 Ti
- NVIDIA GeForce RTX 5080
- NVIDIA GeForce RTX 5090

## 🔑 Key Features

- ✅ CUDA 12.8 compatibility guide
- ✅ Step-by-step installation instructions
- ✅ Troubleshooting common issues
- ✅ Environment verification scripts
- ✅ Backup and restoration strategies

## ⚡ Quick Start

```bash
# Create environment
conda create -n py3d python=3.10
conda activate py3d

# Install PyTorch with CUDA 12.8
pip install torch==2.7.0+cu128 --index-url https://download.pytorch.org/whl/cu128

# Install TorchVision (CRITICAL: use --no-deps)
pip install torchvision==0.22.0+cu128 --index-url https://download.pytorch.org/whl/cu128 --no-deps

# Install PyTorch3D
# Download the appropriate wheel from: https://miropsota.github.io/torch_packages_builder/pytorch3d/
pip install pytorch3d-0.7.9+pt2.7.0cu128-cp310-cp310-win_amd64.whl
```

## 🧪 Verification

Run the included [test.py](test.py) script to verify your installation:

```bash
python test.py
```

Expected output:
```
========================================
📦 PyTorch:   2.7.0+cu128
📦 Vision:    0.22.0+cu128
📦 PyTorch3D: 0.7.9+pt2.7.0cu128
📦 CUDA:      12.8
----------------------------------------
✅ GPU Detected: NVIDIA GeForce RTX 5070 Ti
✅ TorchVision Ops (C++ Extension): OK
✅ PyTorch3D Mesh (CUDA): OK, Verts=12
========================================
```

## ⚠️ Important Notes

1. **DO NOT** use `pip install torch` or `pip install torchvision` without specifying versions and index URL
2. **ALWAYS** use `--no-deps` when installing TorchVision to prevent automatic downgrade
3. **VERIFY** all package versions match CUDA 12.8 (`cu128`)

## 🤝 Contributing

If you encounter issues or have improvements, feel free to open an issue or submit a pull request.

## 📄 License

MIT License

## 🙏 Acknowledgments

- PyTorch Team for CUDA 12.8 preview builds
- [miropsota](https://github.com/miropsota) for PyTorch3D Windows builds
- Community testers for RTX 50 series feedback

---

**Happy Training! 🚀**
