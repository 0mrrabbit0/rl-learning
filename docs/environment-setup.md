# 环境配置指南

本文档说明如何配置强化学习开发环境。

---

## Python 环境

### 推荐版本
- Python 3.8 或更高版本

### 创建虚拟环境

使用 Conda（推荐）：
```bash
conda create -n rl-learning python=3.9
conda activate rl-learning
```

或使用 venv：
```bash
python -m venv rl-env
source rl-env/bin/activate  # Linux/Mac
# 或
rl-env\Scripts\activate  # Windows
```

---

## 核心库安装

### 基础库

```bash
# 数值计算和可视化
pip install numpy pandas matplotlib seaborn

# 深度学习框架（选择其一）
pip install torch torchvision  # PyTorch（推荐）
# 或
pip install tensorflow  # TensorFlow
```

### 强化学习库

```bash
# Gymnasium（OpenAI Gym 的后继）
pip install gymnasium

# Atari 游戏环境
pip install "gymnasium[atari]"
pip install "gymnasium[accept-rom-license]"

# 经典控制环境
pip install "gymnasium[classic-control]"

# MuJoCo（机器人控制，现在免费）
pip install "gymnasium[mujoco]"

# Stable-Baselines3（高质量算法实现）
pip install stable-baselines3

# 额外工具
pip install tensorboard  # 训练可视化
pip install imageio  # 视频录制
pip install opencv-python  # 图像处理
```

---

## 游戏环境

### 超级马里奥

```bash
pip install gym-super-mario-bros
```

### Retro 游戏

```bash
pip install gym-retro
```

安装游戏 ROM：
```bash
# 需要合法获取游戏 ROM 文件
python -m retro.import /path/to/roms/
```

---

## 可视化与实验跟踪

### TensorBoard

```bash
pip install tensorboard
```

使用：
```bash
tensorboard --logdir logs/
```

### Weights & Biases

```bash
pip install wandb

# 登录
wandb login
```

---

## 可选工具

### Jupyter Notebook

```bash
pip install jupyter notebook
# 或
pip install jupyterlab
```

### 代码格式化

```bash
pip install black flake8 isort
```

---

## 验证安装

创建测试脚本 `test_installation.py`：

```python
import gymnasium as gym
import numpy as np
import torch  # 或 import tensorflow as tf

print("NumPy version:", np.__version__)
print("PyTorch version:", torch.__version__)
print("Gymnasium version:", gym.__version__)

# 测试环境
env = gym.make("CartPole-v1")
print("CartPole environment created successfully!")

obs, info = env.reset()
print("Observation shape:", obs.shape)
print("Action space:", env.action_space)

env.close()
print("\nAll tests passed! Environment is ready.")
```

运行：
```bash
python test_installation.py
```

---

## 常见问题

### 问题1：Atari ROM 许可
如果遇到 ROM 许可问题：
```bash
pip install "gymnasium[accept-rom-license]"
```

### 问题2：显示问题（Linux）
如果无法显示环境画面：
```bash
sudo apt-get install python3-opengl
export DISPLAY=:0
```

### 问题3：MuJoCo 许可
MuJoCo 现在免费，直接安装即可。

---

## GPU 支持（可选）

### PyTorch GPU 版本

```bash
# CUDA 11.8
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118

# CUDA 12.1
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
```

检查 GPU：
```python
import torch
print("CUDA available:", torch.cuda.is_available())
print("CUDA version:", torch.version.cuda)
```

### TensorFlow GPU 版本

```bash
pip install tensorflow[and-cuda]
```

---

## 云平台（免费 GPU）

### Google Colab
- 访问：https://colab.research.google.com/
- 免费 GPU/TPU
- 无需本地配置

### Kaggle Notebooks
- 访问：https://www.kaggle.com/
- 免费 GPU（每周 30 小时）

---

## 完整环境导出

安装完成后，导出环境配置：

```bash
# Conda
conda env export > environment.yml

# pip
pip freeze > requirements.txt
```

在新机器上恢复：

```bash
# Conda
conda env create -f environment.yml

# pip
pip install -r requirements.txt
```

---

## 建议的开发工具

### IDE
- **VS Code**（推荐）：轻量，插件丰富
- **PyCharm**：功能强大

### VS Code 推荐插件
- Python
- Jupyter
- Pylance
- GitLens

---

## 下一步

环境配置完成后，从 `chapters/ch01-intro/` 开始学习！

如有问题，请查看各库的官方文档或在社区求助。
