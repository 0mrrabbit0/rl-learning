# 具身智能领域的强化学习调研

> 本文档专注于具身智能中**真正使用强化学习（RL）**的方法，不包括 VLA 模型（RT-2, Octo, OpenVLA 等）。
>
> 更新日期：2026-05-31

## 详细调研索引

- [操作领域 RL 详细调研](embodied-manipulation-rl.md) — HIL-SERL、SERL、DexGraspRL、Sim2Real 操作、触觉 RL、奖励塑形等
- [运动控制 RL 详细调研](embodied-locomotion-rl.md) — RL+MPC/WBC、四足跑酷、人形运动、Sim2Real 迁移等

---

## 一、操作（Manipulation）领域核心 RL 工作

### 1.1 真实世界 RL

| 论文 | 年份 | 核心方法 | 重要程度 |
|------|------|---------|---------|
| **HIL-SERL** (Science Robotics) | 2025 | 人在回路 RL，20-30 个演示 + 在线学习 + 人类干预，1-2.5h 达近 100% 成功率 | 必读 |
| **SERL** (CoRL) | 2024 | 样本高效真实世界 RL 框架，25-50 分钟训练出策略 | 必读 |
| **DexGraspRL** | 2025 | 真实世界直接训练灵巧抓取，IL 预训练 + RL 微调，92% 成功率 | 必读 |
| **QT-Opt** (Google) | 2018 | 分布式 Q-learning，580k+ 真实抓取尝试，96% 成功率 | 必读 |
| **ViTaL** | 2025 | 视觉+触觉分阶段操作，32 个演示 + 45 分钟在线 RL | 必读 |

### 1.2 Sim2Real 操作

| 论文 | 年份 | 核心方法 | 重要程度 |
|------|------|---------|---------|
| **Sim2Real Dexterous on Humanoids** (CoRL) | 2025 | 自动 real-to-sim 调优 + 策略蒸馏，Fourier GR1 平台 | 必读 |
| **Safe Continual Domain Adaptation** | 2025 | 安全 RL + 持续学习，部署后安全自适应 | 推荐 |
| **Deformable Object Manipulation** (CoRL) | 2018 | 域随机化训练，零样本迁移到真实形变物体 | 推荐 |

### 1.3 核心算法

| 算法/论文 | 年份 | 核心贡献 | 重要程度 |
|-----------|------|---------|---------|
| **SAC** | 2018 | 支撑 60% 已部署连续 RL 智能体，样本效率比 PPO 高 3 倍 | 必读 |
| **TD-MPC2** | 2023 | 隐式世界模型 + 轨迹优化，单模型掌握 80 个任务 | 必读 |
| **DreamerV3** (Nature) | 2025 | 世界模型 RL，固定配置掌握 150+ 任务，样本效率提升 10-100 倍 | 必读 |
| **DrQ-v2** | 2021 | 从像素直接学习连续控制，单 GPU 8 小时训练 | 必读 |
| **DPPO** (ICLR) | 2025 | 扩散策略 + RL 微调，连续控制 SOTA | 必读 |
| **残差 RL** (ICRA) | 2019 | 传统控制器 + RL 残差，提升安全性和样本效率 | 推荐 |

### 1.4 基准环境

| 环境 | 特点 | 链接 |
|------|------|------|
| **ManiSkill3** (RSS 2025) | GPU 并行，30,000+ FPS，12 个任务域 | [GitHub](https://github.com/haosulab/ManiSkill) |
| **RLBench** | 100 个任务，无限演示，多视角 | [GitHub](https://github.com/stepjam/RLBench) |
| **Bi-DexHands** (NeurIPS 2022) | 双手灵巧操作，Isaac Gym，30,000+ FPS | [GitHub](https://github.com/PKU-MARL/DexterousHands) |

---

## 二、运动控制（Locomotion）领域核心 RL 工作

### 2.1 RL + MPC/WBC 融合

| 论文 | 年份 | 核心方法 | 重要程度 |
|------|------|---------|---------|
| **Whole-Body MPC with MuJoCo** | 2025 | iLQR + MuJoCo，四足和人形实时全身 MPC | 必读 |
| **Residual MPC** | 2025 | GPU 并行残差架构，MPC + RL 扭矩层融合 | 必读 |
| **LeVERB** | 2025 | 视觉-语言全身控制，分层框架：VL 策略 + RL WBC | 推荐 |
| **混合 RL-WBC Loco-Manipulation** | 2025 | 无模型 RL + 基于模型 WBC，83% 成功率 | 必读 |

**融合范式要点：**
- 方式一：RL 策略输出目标值，WBC 层执行
- 方式二：用神经网络替换 WBC 堆栈的部分组件
- 核心优势：结合模型控制的可解释性/约束处理 + RL 的地形适应性

### 2.2 四足机器人

| 论文 | 年份 | 核心方法 | 重要程度 |
|------|------|---------|---------|
| **Learning to Walk in Minutes** (CoRL, ETH) | 2021 | Isaac Gym 大规模并行，4 分钟学会行走 | 必读 |
| **RMA** (MIT/Berkeley) | 2021 | 两阶段自适应架构，Unitree A1 多地形部署 | 必读 |
| **Extreme Parkour** (ICRA) | 2024 | Unitree A1 跳跃达自身 2 倍高度/长度 | 必读 |
| **Robot Parkour Learning** (CoRL) | 2023 | 多技能蒸馏 + 视觉策略，零样本迁移 | 必读 |
| **AMP Legged Locomotion** (RA-L) | 2023 | 对抗运动先验，零样本泛化到挑战性地形 | 必读 |
| **ANYmal 系列** (ETH RSL) | 持续 | 从行走到打羽毛球，零样本部署 | 必读 |

### 2.3 双足/人形机器人

| 论文 | 年份 | 核心方法 | 重要程度 |
|------|------|---------|---------|
| **Real-world Humanoid Locomotion** (Science Robotics) | 2024 | 因果 Transformer + 大规模无模型 RL，零样本户外部署 | 必读 |
| **Gait-Conditioned RL** | 2025 | 统一策略实现站/走/跑切换，Unitree G1 验证 | 必读 |
| **Versatile Bipedal Locomotion** (SAGE) | 2025 | 双历史架构，周期+非周期运动统一控制 | 必读 |
| **Humanoid Parkour Learning** | 2024 | 端到端视觉全身控制跑酷 | 推荐 |

### 2.4 Sim2Real 运动控制

**核心发现**（分析 250+ 篇论文）：
- **域随机化**是主导方法，出现在 80+ 项实现中
- 成功迁移通常需要**组合多种技术**，而非单一方法
- **Sim2Sim 验证**（Isaac Gym → MuJoCo）成为标准实践
- **零样本迁移**已成为标准目标

### 2.5 工业界最新

- **Boston Dynamics Atlas** (2026.5)：RL 学习举重 100+ 磅，仿真中练习数百万小时
- **Figure AI** (2025)：端到端 RL 训练人形行走
- **Unitree G1/H1**：多个研究组基于 Unitree 平台 + RL 实现运动控制

---

## 三、关键技术方法

### 3.1 教师-学生蒸馏
- 仿真中用特权信息训练教师 → 蒸馏到仅用有限传感的学生
- 两种方式：顺序两阶段 (D-PPO) 或并发训练 (CTS)

### 3.2 对抗运动先验 (AMP)
- 从运动捕捉数据提取自然运动风格
- 无需手工奖励即可产生自然步态
- 零样本泛化到未见地形

### 3.3 课程学习
- 地形课程：逐渐增加难度
- 障碍密度课程
- 自适应课程：根据策略性能调整

### 3.4 高程映射
- LiDAR/深度相机 → 机器人中心高程图
- 作为 RL 策略的紧凑地形输入

### 3.5 残差学习
- 传统控制器（MPC/WBC）+ RL 残差修正
- 兼顾安全性、可解释性和适应性
- 2025 新进展：指令速度域扩展 78%，奖励提升 20-30%

---

## 四、仿真平台选择

| 平台 | 优势 | 适用场景 |
|------|------|---------|
| **Isaac Gym/Lab** | GPU 加速，数千并行环境，高性能 | 大规模训练、Sim2Real、人形/四足 |
| **MuJoCo** | 物理精度高，学术标准 | 基准测试、连续控制研究、Sim2Sim 验证 |
| **PyBullet** | 免费易用，pip 安装 | 快速入门、教学 |
| **Habitat/AI2-THOR** | 真实 3D 场景 | 视觉导航 |
| **SAPIEN/RoboCasa** | 精细交互、丰富场景 | 家庭机器人、操作任务 |

**推荐组合**：Isaac Gym 训练 + MuJoCo Sim2Sim 验证

---

## 五、核心 GitHub 资源

| 仓库 | 用途 |
|------|------|
| [HIL-SERL](https://github.com/rail-berkeley/hil-serl) | 真实世界 RL 操作框架 |
| [legged_gym](https://github.com/leggedrobotics/legged_gym) | ETH 四足 RL 训练 |
| [humanoid-gym](https://github.com/roboterax/humanoid-gym) | 人形 RL + 零样本 Sim2Real |
| [unitree_rl_gym](https://github.com/unitreerobotics/unitree_rl_gym) | Unitree 机器人 RL |
| [awesome-humanoid-robot-learning](https://github.com/YanjieZe/awesome-humanoid-robot-learning) | 人形 RL 论文列表 |
| [awesome-isaac-gym](https://github.com/robotlearning123/awesome-isaac-gym) | Isaac Gym 资源 |
| [awesome-rl-robotics](https://github.com/fan-ziqi/awesome-rl-robotics) | RL 机器人学资源 |

---

## 六、从游戏 RL 到具身 RL 的关键差异

| 维度 | 游戏 RL | 具身 RL |
|------|---------|--------|
| 动作空间 | 离散（按键） | 连续（关节力矩/速度） |
| 状态 | 像素/简单向量 | 关节位置+速度+力矩+IMU+点云+触觉 |
| 失败代价 | 零（重置即可） | 高（真实机器人可能损坏） |
| 训练环境 | 环境即目标 | 仿真训练→真实部署（Sim2Real gap） |
| 核心算法 | DQN, PPO | SAC, PPO, TD-MPC2 + MPC/WBC 融合 |
| 额外知识 | 无 | 运动学、动力学、接触力学、传感器融合 |

---

## 七、推荐学习路径

1. **连续控制基础**：MuJoCo 经典任务（HalfCheetah, Ant, Humanoid）+ SAC/PPO
2. **仿真平台**：Isaac Gym 官方教程 → legged_gym 跑通四足
3. **Sim2Real**：域随机化原理 → Humanoid-Gym Sim2Sim 验证
4. **操作方向**：SERL/HIL-SERL → ManiSkill3/RLBench 练手
5. **运动方向**：Learning to Walk in Minutes → RMA → Extreme Parkour
6. **前沿跟踪**：CoRL, ICRA, RSS, Science Robotics + awesome 系列仓库

---

**调研完成日期**: 2026-05-31 | **覆盖论文**: 100+ 篇 RL 方法论文 | **时间范围**: 2018-2026
