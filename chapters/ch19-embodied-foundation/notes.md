# 第19章：具身智能中的高级 RL 方法

**状态：待学习**

## 学习目标

1. 掌握真实世界机器人 RL 训练方法（HIL-SERL、SERL）
2. 理解 RL + MPC/WBC 融合控制架构
3. 学习世界模型 RL（TD-MPC2、DreamerV3）在机器人中的应用
4. 理解残差 RL 的思想和应用场景
5. 了解扩散策略 + RL 微调（DPPO）的新范式

## 核心知识点

- **真实世界 RL 操作**
  - HIL-SERL：人在回路 RL，结合人类演示、在线学习与人类干预
  - SERL：样本高效 RL 框架，25-50 分钟训练出策略
  - 二元奖励分类器设计
  - 前向-后向控制器实现自动任务重置

- **RL + 传统控制融合**
  - RL 策略输出目标值 → WBC/MPC 层执行
  - 残差 RL：传统控制器 + RL 修正项
  - Residual MPC：GPU 并行 MPC + RL 残差融合
  - 分层控制：高层 RL 决策 + 低层 MPC/WBC 执行

- **世界模型 RL**
  - TD-MPC2：隐式世界模型 + 潜在空间轨迹优化，单模型 80 个任务
  - DreamerV3：从想象轨迹训练策略，样本效率提升 10-100 倍
  - 世界模型在机器人导航和飞行中的应用

- **扩散策略 + RL**
  - DPPO（ICLR 2025）：用策略梯度微调扩散策略
  - 离线预训练 + 在线 RL 微调的范式

- **触觉 RL**
  - 视觉 + 触觉多模态感知
  - ViTaL：全局视觉到达 + 局部触觉交互
  - 自监督学习方法利用触觉观测

## 前置知识

- 第15章：连续控制（SAC, PPO）
- 第17章：机器人操作基础
- 第18章：运动控制基础
- Actor-Critic 方法

## 推荐练习方向

1. **TD-MPC2 实践**：在 dm_control 任务上运行 TD-MPC2，对比 SAC 的样本效率
2. **残差 RL 实验**：实现简单的 PD 控制器 + RL 残差修正
3. **SERL 代码阅读**：研究 HIL-SERL 的代码架构和奖励设计
4. **世界模型对比**：DreamerV3 vs TD-MPC2 vs DrQ-v2 在相同任务上的表现
5. **分层控制实现**：高层 RL + 低层 PD/PID 控制器的简单 demo

## 学习资源

- HIL-SERL: https://hil-serl.github.io/
- TD-MPC2: https://www.tdmpc2.com/
- DreamerV3: https://github.com/danijar/dreamerv3
- DPPO: https://diffusion-policy.cs.columbia.edu/
- DrQ-v2: https://github.com/facebookresearch/drqv2

## 预计学习时间

3-4 周
