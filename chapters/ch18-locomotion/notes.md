# 第18章：运动控制

**状态：待学习**

## 学习目标

1. 理解腿足机器人运动控制的基本原理
2. 掌握四足机器人步态学习方法
3. 学习双足和人形机器人的平衡与行走控制
4. 了解地形适应和鲁棒运动策略
5. 掌握运动控制中的奖励函数工程和技巧

## 核心知识点

- **四足机器人运动**
  - 步态类型（walk, trot, gallop）
  - 足端轨迹规划
  - 基于 RL 的步态学习（vs 传统 ZMP 方法）
  - ANYmal, Unitree 等平台
  
- **双足与人形机器人**
  - 零力矩点（ZMP）理论
  - 质心动量控制
  - 跌倒恢复策略
  - Cassie, Atlas 等案例
  
- **地形适应**
  - 特权学习（Privileged Learning）
  - 教师-学生蒸馏
  - 高度图和地形感知
  - 楼梯、斜坡、障碍物通过
  
- **运动控制技巧**
  - 奖励函数设计（速度跟踪、平滑性、能耗）
  - 参考运动模仿（Motion Imitation）
  - 对称性约束和先验知识
  - PD 控制器作为基线
  
- **高级话题**
  - 跑酷和敏捷运动
  - 全向运动控制
  - 多模态运动（行走、跳跃、滚动）

## 前置知识

- 第15章：连续控制
- 第16章：Sim2Real 迁移
- 机器人动力学基础
- MuJoCo 或 Isaac Gym 使用经验

## 推荐练习方向

1. **基础行走**：训练 Ant 或 Hopper 环境中的简单前进任务
2. **速度跟踪**：实现机器人跟随随机变化的目标速度
3. **地形适应**：训练在随机生成地形上行走的策略
4. **四足步态**：在 Unitree A1 模型上学习 trot 步态
5. **人形平衡**：训练 Humanoid 环境中的站立和行走

## 学习资源

- "Learning Quadrupedal Locomotion over Challenging Terrain" (ETH Zurich)
- Isaac Gym 的 Legged Gym 仓库
- MIT Mini Cheetah 相关论文
- DeepMind 的 MuJoCo 运动控制工作
- Unitree Robotics 开源代码

## 预计学习时间

3-4 周

## 备注

运动控制是具身智能的经典问题，也是 Sim2Real 成功案例最多的领域。建议重点关注 Isaac Gym 的高性能训练方法。
