# 超级马里奥通关 AI 项目

## 项目目标

使用深度强化学习训练一个能够通关超级马里奥的 AI 智能体。

---

## 环境信息

**环境名称**：`gym-super-mario-bros`

**安装**：
```bash
pip install gym-super-mario-bros
```

**状态空间**：
- 图像观察：240x256x3 RGB 图像
- 需要预处理：灰度化、缩放

**动作空间**：
- 简化动作空间：['NOOP', 'right', 'right+A', 'right+B', 'right+A+B', 'A', 'left']
- 完整动作空间：所有按键组合

**奖励**：
- 前进获得奖励
- 死亡获得负奖励
- 通关获得大奖励

---

## 算法选择

### 建议算法
1. **DQN**：适合离散动作空间
2. **PPO**：更稳定，适合长期训练

### 技术要点
- 图像预处理：灰度化、缩放到 84x84
- 帧跳跃：每 4 帧采样一次动作
- 帧堆叠：堆叠 4 帧作为状态
- 奖励裁剪：避免奖励尺度过大

---

## 文件结构

```
mario/
├── README.md           # 本文件
├── config.py           # 配置参数
├── env_setup.py        # 环境设置和包装
├── model.py            # 神经网络模型
├── agent.py            # DQN/PPO 智能体
├── train.py            # 训练脚本
├── eval.py             # 评估脚本
├── checkpoints/        # 模型检查点
├── logs/               # 训练日志
└── videos/             # 游戏录像
```

---

## 训练步骤

### 1. 环境测试
先运行环境，观察游戏和奖励：
```python
python env_setup.py
```

### 2. 开始训练
```python
python train.py --algo dqn --timesteps 1000000
```

### 3. 监控训练
使用 TensorBoard：
```bash
tensorboard --logdir logs/
```

### 4. 评估模型
```python
python eval.py --checkpoint checkpoints/best_model.pth
```

---

## 超参数配置

### DQN 配置示例
```python
config = {
    'learning_rate': 1e-4,
    'gamma': 0.99,
    'epsilon_start': 1.0,
    'epsilon_end': 0.01,
    'epsilon_decay': 100000,
    'batch_size': 32,
    'buffer_size': 100000,
    'target_update_freq': 1000,
}
```

---

## 挑战与解决方案

### 挑战1：稀疏奖励
- **问题**：智能体很难获得奖励信号
- **解决**：奖励塑形，增加中间奖励

### 挑战2：训练不稳定
- **问题**：奖励波动大
- **解决**：调整学习率，增加训练样本

### 挑战3：过拟合
- **问题**：只学会了第一关
- **解决**：训练多个关卡，增加数据多样性

---

## 参考资料

- [Gym Super Mario Bros 文档](https://github.com/Kautenja/gym-super-mario-bros)
- [DQN 论文](https://www.nature.com/articles/nature14236)
- 相关 GitHub 项目

---

## 项目进度

- [ ] 环境搭建
- [ ] 实现 DQN/PPO
- [ ] 完成初步训练
- [ ] 优化超参数
- [ ] 通关第一关
- [ ] 录制演示视频
- [ ] 撰写项目报告

---

**项目开始日期**：

**项目完成日期**：
