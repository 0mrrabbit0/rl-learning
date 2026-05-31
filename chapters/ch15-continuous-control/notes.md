# 第15章：连续控制

**状态：待学习**

## 学习目标

1. 理解连续动作空间与离散动作空间的本质区别
2. 掌握连续控制中的策略梯度方法（DDPG、TD3、SAC）
3. 学习连续策略的表示方法（高斯策略、确定性策略）
4. 理解探索策略在连续空间中的设计
5. 掌握连续控制算法的调试和超参数调优技巧

## 核心知识点

- **连续动作空间特性**
  - 无限动作选择的挑战
  - 动作边界处理（clip, tanh）
  - 与离散控制的算法差异
  
- **确定性策略梯度（DPG/DDPG）**
  - Actor-Critic 架构在连续控制中的应用
  - 确定性策略梯度定理
  - Experience Replay 和 Target Network
  - 探索噪声（OU Noise, Gaussian Noise）
  
- **Twin Delayed DDPG (TD3)**
  - Double Q-learning 缓解过估计
  - 延迟策略更新
  - 目标策略平滑
  
- **Soft Actor-Critic (SAC)**
  - 最大熵强化学习框架
  - 自动温度调节
  - 随机策略的优势
  
- **其他方法**
  - PPO 在连续控制中的应用
  - TRPO 的理论优势
  - 分布式训练（IMPALA, Ape-X）

## 前置知识

- 第6章：策略梯度方法
- 第8章：Actor-Critic
- 第9章：DQN（理解经验回放和目标网络）
- 第14章：仿真环境基础

## 推荐练习方向

1. **DDPG 实现**：在 Pendulum-v1 或 LunarLanderContinuous-v2 上实现 DDPG
2. **TD3 改进**：在 DDPG 基础上添加 TD3 的三个改进技巧
3. **SAC 应用**：使用 Stable-Baselines3 的 SAC 训练 MuJoCo 环境
4. **超参数调优**：对比不同学习率、网络结构、噪声参数的影响
5. **算法对比**：在同一环境上对比 DDPG、TD3、SAC、PPO 的性能

## 学习资源

- DDPG 论文: "Continuous Control with Deep RL"
- TD3 论文: "Addressing Function Approximation Error"
- SAC 论文: "Soft Actor-Critic Algorithms and Applications"
- Stable-Baselines3 文档

## 预计学习时间

3-4 周

## 备注

连续控制是具身智能的核心技术，建议重点掌握 SAC 和 TD3，它们在机器人控制中应用最广泛。
