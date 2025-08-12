# GPU Usage Guidance

This environment already has a GPU-enabled **PyTorch** (`torch 2.5.1+cu121`). PyTorch sees your GPU (GeForce GTX 1650). **TensorFlow** in this native Windows venv is CPU-only (TF > 2.10 drops native Windows GPU wheels).

## Options

1. Continue with PyTorch (simplest) – already functional.
2. Use TensorFlow GPU via WSL2 (recommended if TF required).
3. Use Docker + `tensorflow/tensorflow:latest-gpu`.
4. (Legacy) Downgrade to TF 2.10 with specific CUDA 11.2 + cuDNN 8.1 on Python <=3.10 (not advised long-term).

## Quick Diagnostics

```powershell
python gpu_check.py
```
Outputs JSON including PyTorch CUDA status and (expected empty) TensorFlow GPU list.

## Quick PyTorch Training Smoke Test

```powershell
python torch_quick_train.py --epochs 3 --n 150000
```

Expect to see `Using device: cuda` and epoch times leveraging the GPU.

## TensorFlow GPU via WSL2 (Outline)

```powershell
wsl --install -d Ubuntu   # (once, requires reboot)
wsl                       # enter Ubuntu
```
Inside Ubuntu:
```bash
python3 -m venv tf-gpu && source tf-gpu/bin/activate
python -m pip install --upgrade pip
pip install tensorflow
python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"
```
If a GPU device shows, you're set.

## Docker TensorFlow GPU (Alternative)

Install Docker Desktop + NVIDIA Container Toolkit, then:
```powershell
docker run --gpus all -it --rm tensorflow/tensorflow:latest-gpu python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"
```

## Legacy Native TF 2.10 (Not Recommended)

Only if you must have TF on bare Windows and accept older versions:
1. New env with Python 3.9 or 3.10
2. Install matching CUDA 11.2 toolkit + cuDNN 8.1
3. `pip install tensorflow==2.10.1`

## Next Steps

Decide which framework you'll use for GPU workloads. For PyTorch, you're ready now; expand your project outside of the virtualenv directory for cleaner structure. For TensorFlow, choose WSL2 or Docker and migrate notebooks/code there.

---
Generated helper docs & scripts for streamlined GPU verification.
