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