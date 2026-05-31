# 具身智能运动控制中的强化学习方法调研报告

> 调研日期: 2026-05-31  
> 调研范围: 基于强化学习（RL）的运动控制（Locomotion）方法  
> 排除范围: VLA (Vision-Language-Action) 模型

---

## 目录

1. [RL + MPC / WBC 融合方法](#1-rl--mpc--wbc-融合方法)
2. [四足机器人 RL 运动控制](#2-四足机器人-rl-运动控制)
3. [双足/人形机器人 RL](#3-双足人形机器人-rl)
4. [Sim2Real 运动控制](#4-sim2real-运动控制)
5. [最新突破（2024-2026）](#5-最新突破2024-2026)
6. [关键技术方法](#6-关键技术方法)
7. [训练框架与工具](#7-训练框架与工具)

---

## 1. RL + MPC / WBC 融合方法

### 1.1 Whole-Body Model-Predictive Control of Legged Robots with MuJoCo

- **作者**: John Zhang et al.
- **发表**: arXiv 2025年3月 ([2503.04613](https://arxiv.org/abs/2503.04613))
- **核心贡献**: 使用 iterative LQR (iLQR) 算法结合 MuJoCo 动力学实现四足和人形机器人的实时全身 MPC 控制，成功在多种硬件平台上进行动态四足运动、双足行走和全尺寸人形机器人双足运动的实验验证
- **重要程度**: 必读
- **关键技术**: iLQR, MuJoCo, 全身控制（WBC）
- **链接**: [arXiv](https://arxiv.org/abs/2503.04613) | [项目页](https://johnzhang3.github.io/mujoco_ilqr/)

### 1.2 Residual MPC: Blending Reinforcement Learning with GPU-Parallelized Model Predictive Control

- **作者**: 作者不详
- **发表**: arXiv 2025年10月 ([2510.12717](https://arxiv.org/abs/2510.12717))
- **核心贡献**: 提出 GPU 并行的残差架构，在扭矩控制层面紧密集成 MPC 和 RL，残差策略学习对 MPC 输出进行针对性修正，结合模型控制的可解释性和约束处理能力与 RL 的适应性
- **重要程度**: 必读
- **关键技术**: 残差学习（Residual Learning）、MPC + RL 混合、GPU 并行化
- **链接**: [arXiv](https://arxiv.org/abs/2510.12717)

### 1.3 LeVERB: Humanoid Whole-Body Control

- **作者**: Xue et al.
- **发表**: arXiv 2025年6月 ([2506.13751](https://arxiv.org/abs/2506.13751))
- **核心贡献**: 首个视觉-语言全身控制潜在动作模型，使用分层框架，视觉-语言策略学习潜在动作词汇表，强化学习的 WBC 策略生成动力学级别的命令
- **重要程度**: 推荐
- **关键技术**: Vision-Language-Encoded Behavior, 分层控制, 全身控制
- **链接**: [PDF](https://people.eecs.berkeley.edu/~sastry/pubs/Pdfs%20of%202025/XueLeVERB2025.pdf)

### 1.4 WBC + RL 融合的一般范式

- **核心思路**: iFLYTEK (2025) 指出 WBC、ZMP 和 MPC 等经典运动算法的共同局限：数学模型简化只能在特定环境中产生稳定行为，在非结构化地形上失效，因此需要引入强化学习以实现地形鲁棒性
- **两种主要融合方式**:
  1. 学习策略输出目标值，由下游 WBC 层使用
  2. 用学习神经网络替换 WBC 堆栈的部分组件
- **重要程度**: 必读（概念框架）
- **相关文献**: [PatSnap WBC for Humanoid](https://www.patsnap.com/resources/blog/articles/whole-body-control-for-humanoid-robot-locomotion-2/)

---

## 2. 四足机器人 RL 运动控制

### 2.1 经典基础工作

#### Learning to Walk in Minutes Using Massively Parallel Deep Reinforcement Learning

- **作者**: Nikita Rudin, David Hoeller, Philipp Reist, Marco Hutter (ETH Zurich)
- **发表**: CoRL 2021 ([2109.11978](https://arxiv.org/abs/2109.11978))
- **核心贡献**: 利用 Isaac Gym 在单个 GPU 上进行大规模并行化训练，在平坦地形上不到 4 分钟学会行走，在崎岖地形上 20 分钟内完成训练；使用多达 16384 个并行机器人环境；在阶梯爬升和下降任务中接近 100% 成功率（最高 0.2m）
- **重要程度**: 必读
- **关键技术**: Isaac Gym, 大规模并行化, PPO, GPU 端到端训练
- **链接**: [arXiv](https://arxiv.org/abs/2109.11978) | [PDF](https://proceedings.mlr.press/v164/rudin22a/rudin22a.pdf)

#### RMA: Rapid Motor Adaptation for Legged Robots

- **作者**: Ashish Kumar et al. (MIT/UC Berkeley)
- **发表**: arXiv 2021 ([2107.04034](https://arxiv.org/abs/2107.04034))
- **核心贡献**: 两阶段架构（基础策略 + 自适应模块），实现在线快速适应；基础策略和环境因子编码器使用 PPO 联合训练；在 Unitree A1 机器人上实现多种困难地形的部署（岩石、滑面、可变形表面等），达到 73.5% 成功率，显著优于域随机化基线
- **重要程度**: 必读
- **关键技术**: 快速在线适应, 教师-学生架构, 特权信息, PPO
- **链接**: [arXiv](https://arxiv.org/abs/2107.04034) | [项目页](https://ashish-kmr.github.io/rma-legged-robots/) | [MIT项目](https://agility.csail.mit.edu/)

### 2.2 地形自适应

#### Terrain-Adaptive Locomotion Skills Using Deep Reinforcement Learning

- **作者**: Xue Bin Peng et al. (University of British Columbia)
- **发表**: ACM Transactions on Graphics 2016 ([论文链接](https://dl.acm.org/doi/10.1145/2897824.2925881))
- **核心贡献**: 使用混合专家演员-评论家（MACE）方法学习地形自适应动态运动技能，以高维状态和地形描述作为输入，参数化跳跃或步态作为输出动作；MACE 比单一 actor-critic 方法学习更快，且专家展现出专业化特征
- **重要程度**: 必读（开创性工作）
- **关键技术**: 混合专家（Mixture of Experts）, Actor-Critic, 地形适应
- **链接**: [项目页](https://www.cs.ubc.ca/~van/papers/2016-TOG-deepRL/index.html) | [GitHub](https://github.com/xbpeng/DeepTerrainRL)

#### Learning Terrain-Specialized Policies for Adaptive Locomotion in Challenging Environments

- **作者**: 作者不详
- **发表**: arXiv 2025年9月 ([2509.20635](https://arxiv.org/abs/2509.20635))
- **核心贡献**: 分层强化学习框架，利用地形专业化策略和课程学习增强复杂环境中的敏捷性和跟踪性能
- **重要程度**: 推荐
- **关键技术**: 分层 RL, 课程学习, 地形专业化策略
- **链接**: [arXiv](https://arxiv.org/html/2509.20635v1)

### 2.3 敏捷运动与跑酷

#### Extreme Parkour with Legged Robots

- **作者**: Xuxin Cheng, Kexin Shi, Ananye Agarwal, Deepak Pathak
- **发表**: ICRA 2024, arXiv 2023 ([2309.14341](https://arxiv.org/abs/2309.14341))
- **核心贡献**: 在低成本 Unitree A1 机器人上实现极限跑酷，跳跃高度和长度达到机器人自身的 2 倍；训练需要 10-15k 迭代（NVIDIA 3090 GPU 上 8-10 小时）；实现攀爬、跳跃、越过障碍等极限动作
- **重要程度**: 必读
- **关键技术**: 极限运动学习, 跑酷技能, PPO
- **链接**: [arXiv](https://arxiv.org/abs/2309.14341) | [GitHub](https://github.com/chengxuxin/extreme-parkour)

#### Robot Parkour Learning

- **作者**: Z. Zhuang, Z. Fu, J. Wang, C. Atkeson, S. Schwertfeger, C. Finn, H. Zhao
- **发表**: CoRL 2023 ([2309.05665](https://arxiv.org/abs/2309.05665))
- **核心贡献**: 提出强化学习方法生成跑酷技能（攀爬高障碍、跨越大间隙、匍匐穿越低障碍、挤过薄缝、奔跑）；将技能蒸馏到单一视觉跑酷策略；使用自我中心深度相机在四足机器人上实现零样本迁移，使两种不同低成本机器人能够自主选择和执行适当的跑酷技能
- **重要程度**: 必读
- **关键技术**: 技能学习, 策略蒸馏, 自我中心视觉, 零样本迁移
- **链接**: [arXiv](https://arxiv.org/abs/2309.05665) | [项目页](https://robot-parkour.github.io/)

#### PIE: Parkour with Implicit-Explicit Learning Framework for Legged Robots

- **作者**: 作者不详
- **发表**: arXiv 2024年8月 ([2408.13740](https://arxiv.org/abs/2408.13740))
- **核心贡献**: 提升四足机器人跑酷能力的隐式-显式学习框架；完全在仿真中训练，成功实现零样本真实世界部署
- **重要程度**: 推荐
- **关键技术**: 隐式-显式学习, 零样本迁移
- **链接**: [arXiv](https://arxiv.org/html/2408.13740v1)

#### SoloParkour: Constrained Reinforcement Learning for Visual Locomotion from Privileged Experience

- **作者**: 作者不详
- **发表**: arXiv 2024年9月 ([2409.13678](https://arxiv.org/abs/2409.13678))
- **核心贡献**: 将机器人跑酷表述为约束强化学习问题，在机器人物理极限内最大化敏捷技能的涌现同时确保安全性；首先使用有关机器人周围环境的特权信息训练无视觉策略，然后从特权策略生成经验来热启动样本高效的离线策略 RL 算法，使机器人能够从深度图像适应行为，同时规避高计算成本；在 Solo-12 机器人上展示行走、攀爬、跳跃和爬行能力
- **重要程度**: 推荐
- **关键技术**: 约束 RL, 特权信息, 视觉运动控制, 离线策略学习
- **链接**: [arXiv](https://arxiv.org/abs/2409.13678) | [项目页](https://gepetto.github.io/SoloParkour/)

#### Parkour in the Wild: Learning a General and Extensible Agile Locomotion Policy using Multi-Expert Distillation and RL Fine-tuning

- **作者**: 作者不详
- **发表**: arXiv 2025年5月 ([2505.11164](https://arxiv.org/abs/2505.11164))
- **核心贡献**: 结合多专家蒸馏和强化学习微调实现腿足机器人敏捷运动的鲁棒泛化；在 ANYmal D 机器人上部署，验证策略在复杂环境中的敏捷性和鲁棒性
- **重要程度**: 推荐
- **关键技术**: 多专家蒸馏, RL 微调, ANYmal 机器人
- **链接**: [arXiv](https://arxiv.org/abs/2505.11164) | [项目页](https://arxiv.org/html/2505.11164v1)

#### Learning Robust and Agile Legged Locomotion Using Adversarial Motion Priors

- **作者**: 作者不详
- **发表**: IEEE Robotics and Automation Letters 2023年8月 ([论文链接](https://ieeexplore.ieee.org/document/10167753/))
- **核心贡献**: 在运动策略训练中结合对抗运动先验（AMP），展示从平坦地形运动数据集到真实世界挑战性地形的零样本泛化；首个能够在鲁棒地穿越挑战性地形的同时快速移动的盲运动系统；在 Unitree Go1 四足机器人上使用仅有 IMU 和关节编码器的本体感受传感器实现；使用 AMP 训练使策略能从数据中提取能量高效的策略
- **重要程度**: 必读
- **关键技术**: 对抗运动先验（AMP）, 运动模仿, 能量效率, 零样本泛化
- **链接**: [IEEE Xplore](https://ieeexplore.ieee.org/document/10167753/) | [YouTube](https://www.youtube.com/watch?v=flhpJPHA4YM)

### 2.4 ETH Zurich ANYmal 系列

#### ANYmal 系列研究概览

- **机构**: ETH Zurich Robotic Systems Lab (RSL)
- **研究方向**: 腿足运动的基础研究，结合机器人设计、先进感知和机器学习
- **重要程度**: 必读（持续研究）
- **关键成果**:
  - 通过在仿真中训练多功能控制策略（随机化地形和物理参数），实现在 ANYmal 平台上的零样本部署
  - 实现"即插即用"运动控制——从数小时的高山山脊穿越到自主地下探索
  - Sim-to-real 迁移技术：通过域随机化、自适应控制策略和仔细的仿真设计缩小 sim-to-real 差距
  - 并行方法训练四足机器人在挑战性地形上行走，平坦地形训练不到 4 分钟，不平坦地形 20 分钟
- **最新工作**: ANYmal-D 机器人学习打羽毛球（2025年9月）
  - 使用强化学习、先进视觉和精确运动控制
  - 基于 RL 的控制系统准确跟踪羽毛球飞行，预测轨迹，移动到球场拦截并回击
  - 对抗人类玩家测试，能够在不同速度和角度回击，实现最多 10 次连续击球
- **相关资源**: [RSL官网](https://rsl.ethz.ch/research/researchtopics/legged-locomotion.html) | [GitHub legged_gym](https://github.com/leggedrobotics/legged_gym)

#### Parkour in the Wild with ANYmal (Science Robotics 2024)

- **作者**: D. Hoeller, N. Rudin, D. Sako, M. Hutter
- **发表**: Science Robotics 2024
- **核心贡献**: ANYmal 机器人的敏捷导航学习，实现野外跑酷能力
- **重要程度**: 必读
- **链接**: 见 Science Robotics

### 2.5 最新四足运动控制进展（2025-2026）

#### LocoMamba: Vision-Driven Locomotion via End-to-End Deep Reinforcement Learning with Mamba

- **作者**: 作者不详
- **发表**: 2025年12月发表于期刊 ([2508.11849](https://arxiv.org/abs/2508.11849))
- **核心贡献**: 基于选择性状态空间模型（Mamba）的视觉驱动跨模态深度 RL 框架；使用堆叠 Mamba 层通过接近线性时间的选择性扫描融合 tokens；相比基于 Transformer 的方法具有效率优势；使用多层感知机嵌入本体感受状态，轻量级 CNN 对深度图像进行 patch 化，产生紧凑 tokens；在地形和外观随机化以及障碍密度课程下使用 PPO 端到端优化策略和价值函数
- **重要程度**: 推荐
- **关键技术**: Mamba (状态空间模型), 视觉驱动, 深度相机, PPO, 课程学习
- **链接**: [arXiv](https://arxiv.org/abs/2508.11849) | [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S1474034625011231)

#### Robust Reinforcement Learning-Based Locomotion for Resource-Constrained Quadrupeds with Exteroceptive Sensing

- **作者**: ETH Zurich PBL
- **发表**: arXiv 2025年5月 ([2505.12537](https://arxiv.org/abs/2505.12537))
- **核心贡献**: 针对资源受限小型四足机器人在挑战性地形中的鲁棒强化学习外感知运动控制器；利用实时高程映射；解决紧凑型四足机器人地形感知的计算需求
- **重要程度**: 推荐
- **关键技术**: 高程映射（Elevation Mapping）, 外感知（Exteroceptive Sensing）, 资源受限系统
- **链接**: [arXiv](https://arxiv.org/abs/2505.12537) | [GitHub](https://github.com/ETH-PBL/elmap-rl-controller)

#### Quadruped Robot Locomotion Based on Deep Learning Rules (2025)

- **作者**: 作者不详
- **发表**: MDPI 2025 ([论文链接](https://www.mdpi.com/2673-4591/87/1/100))
- **核心贡献**: 使用 PPO 强化学习框架实现稳定四足运动，实现垂直重心振荡减少 87.5%（2025年7月发表）
- **重要程度**: 推荐
- **关键技术**: PPO, 运动稳定性, 重心控制
- **链接**: [MDPI](https://www.mdpi.com/2673-4591/87/1/100)

#### Reinforcement Learning-Based Locomotion Control for a Lunar Quadruped Robot

- **作者**: 作者不详
- **发表**: Mathematics 2026年3月 ([论文链接](https://doi.org/10.3390/math14050848))
- **核心贡献**: 设计用于月球探索的四足机器人原型，使用 PPO 强化学习算法进行关节摩擦参数识别，解决外星体极端温度变化带来的挑战
- **重要程度**: 进阶（特殊应用）
- **关键技术**: PPO, 月球环境适应, 参数识别
- **链接**: [Mathematics](https://doi.org/10.3390/math14050848)

#### Deep Reinforcement Learning of Quadrupedal Gaits without Motion References

- **作者**: 作者不详
- **发表**: 2025年11月
- **核心贡献**: 首次记录到在没有运动参考数据的情况下使用深度强化学习实现 pace 步态，证明复杂步态开发不需要参考数据
- **重要程度**: 推荐
- **关键技术**: 无参考步态学习, 步态涌现
- **链接**: [Taylor & Francis](https://www.tandfonline.com/doi/full/10.1080/01691864.2025.2587837)

---

## 3. 双足/人形机器人 RL

### 3.1 人形机器人多步态控制

#### Gait-Conditioned Reinforcement Learning with Multi-Phase Curriculum for Humanoid Locomotion

- **作者**: 作者不详
- **发表**: arXiv 2025年5月, IEEE 会议出版 ([2505.20619](https://arxiv.org/abs/2505.20619))
- **核心贡献**: 统一的步态条件强化学习框架，使人形机器人在单一循环策略内实现站立、行走、奔跑和平滑过渡；使用紧凑的奖励路由机制，根据 one-hot 步态 ID 动态激活步态特定目标；包含人类启发的奖励项以促进生物力学自然运动（如直膝站立姿态和协调的手臂-腿摆动），无需动作捕捉数据；在真实 Unitree G1 人形机器人上验证站立、行走和行走-站立过渡，展示稳定且协调的运动
- **重要程度**: 必读
- **关键技术**: 步态条件控制, 多步态统一策略, Unitree G1, 奖励路由
- **链接**: [arXiv](https://arxiv.org/abs/2505.20619) | [IEEE Xplore](https://ieeexplore.ieee.org/document/11203058/)

### 3.2 基于 Transformer 的人形运动控制

#### Real-world humanoid locomotion with reinforcement learning

- **作者**: 作者不详
- **发表**: Science Robotics 2024 ([论文链接](https://www.science.org/doi/10.1126/scirobotics.adi9579))
- **核心贡献**: 完全基于学习的方法用于真实世界人形运动；使用因果 Transformer 控制器，以本体感受观测和动作历史作为输入预测下一个动作；使用大规模无模型强化学习在仿真中的随机环境集成上训练模型；零样本部署到真实世界，控制器能够在各种户外地形上行走，对外部干扰鲁棒，并能在上下文中适应
- **重要程度**: 必读
- **关键技术**: Causal Transformer, 无模型 RL, 零样本迁移, 户外行走
- **链接**: [Science Robotics](https://www.science.org/doi/10.1126/scirobotics.adi9579)

### 3.3 地形适应的双足行走

#### Robust Humanoid Walking on Compliant and Uneven Terrain with Deep Reinforcement Learning

- **作者**: 作者不详
- **发表**: arXiv 2025年4月 ([2504.13619](https://arxiv.org/abs/2504.13619))
- **核心贡献**: 简单的训练课程，通过在仿真中暴露 RL 代理于随机化地形，仅使用本体感受反馈在真实人形机器人上实现鲁棒行走；端到端双足运动策略在 HRP-5P 人形机器人上展示在实验室内外多种困难地形上的广泛真实机器人性能
- **重要程度**: 必读
- **关键技术**: 地形课程, 域随机化, 本体感受控制, HRP-5P
- **链接**: [arXiv](https://arxiv.org/abs/2504.13619)

### 3.4 双足运动的系统性研究

#### Reinforcement learning for versatile, dynamic, and robust bipedal locomotion control

- **作者**: Zhongyu Li, Xue Bin Peng, Pieter Abbeel, Sergey Levine, Glen Berseth, Koushil Sreenath
- **发表**: SAGE Journals 2025 ([论文链接](https://journals.sagepub.com/doi/full/10.1177/02783649241285161))
- **核心贡献**: 使用深度强化学习为双足机器人创建动态运动控制器，开发多样化双足技能的通用控制解决方案，包括周期性行走和奔跑以及非周期性跳跃和站立；结合新颖的双历史架构，利用机器人的长期和短期输入/输出历史
- **重要程度**: 必读
- **关键技术**: 双历史架构, 多技能控制, 周期与非周期运动
- **链接**: [SAGE](https://journals.sagepub.com/doi/full/10.1177/02783649241285161)

#### Deep Reinforcement Learning for Robotic Bipedal Locomotion: A Brief Survey

- **作者**: 作者不详
- **发表**: Artificial Intelligence Review 2025年12月 ([论文链接](https://link.springer.com/article/10.1007/s10462-025-11451-z))
- **核心贡献**: 综述 2018 年至 2024 年 4 月的文献，专注于使用"深度强化学习"结合"双足运动"和"双足行走"的 DRL 框架；近期发展引入复杂任务如动态爬楼梯、跑酷风格运动和 loco-manipulation，超越早期主要关注基本行走稳定的框架
- **重要程度**: 必读（综述）
- **关键技术**: DRL 综述, 双足运动
- **链接**: [Springer](https://link.springer.com/article/10.1007/s10462-025-11451-z) | [arXiv HTML](https://arxiv.org/html/2404.17070v5)

### 3.5 人形机器人 Loco-Manipulation

#### Robust Visuomotor Control for Humanoid Loco-Manipulation Using Hybrid Reinforcement Learning

- **作者**: 作者不详
- **发表**: PMC 2025 ([论文链接](https://pmc.ncbi.nlm.nih.gov/articles/PMC12292580/))
- **核心贡献**: 混合 RL-WBC 系统，提出针对人形机器人的 loco-manipulation 控制框架，在机器人任务空间中基于无模型 RL 之上利用基于模型的控制；在接触丰富的 loco-manipulation 任务中实现 83% 的平均成功率，是首个在真实世界人形系统上成功实现深度强化学习视觉运动策略用于 loco-manipulation 任务的工作
- **重要程度**: 必读
- **关键技术**: Loco-Manipulation, 视觉运动控制, 混合 RL-WBC, 接触丰富任务
- **链接**: [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12292580/) | [MDPI](https://www.mdpi.com/2313-7673/10/7/469)

### 3.6 视觉双足运动

#### Learning Vision-Based Bipedal Locomotion for Challenging Terrain

- **作者**: 作者不详
- **发表**: arXiv 2023年9月 ([2309.14594](https://arxiv.org/abs/2309.14594))
- **核心贡献**: 视觉模块使用仅在仿真中的数据训练，将来自单个深度相机的自我中心视图转换为机器人局部框架中的地形高程图；架构包括控制策略（输入为本体感受信息和机器人前方局部区域的高程图）和高程图预测器（使用本体感受和自我中心深度图像预测控制策略的高程图）
- **重要程度**: 必读
- **关键技术**: 视觉双足运动, 高程图预测, 深度相机, Sim-to-Real
- **链接**: [arXiv](https://arxiv.org/html/2309.14594v2)

### 3.7 人形跑酷

#### Humanoid Parkour Learning

- **作者**: 作者不详
- **发表**: arXiv 2024年6月 ([2406.10759](https://arxiv.org/abs/2406.10759))
- **核心贡献**: 学习人形机器人端到端基于视觉的全身控制跑酷策略的框架，使人形机器人能够跳上 0.42m 平台、跨越障碍物、0.8m 间隙等
- **重要程度**: 推荐
- **关键技术**: 人形跑酷, 视觉全身控制, 端到端学习
- **链接**: [arXiv](https://arxiv.org/html/2406.10759v2)

### 3.8 Unitree 人形机器人应用

#### Deep Reinforcement Learning for Real-World Humanoid Robot Locomotion Control with Automatic Reward Learning

- **作者**: 作者不详
- **发表**: Research 期刊 ([论文链接](https://spj.science.org/doi/10.34133/research.1123))
- **核心贡献**: 自动奖励学习方法，使用双层优化框架为 DRL 人形机器人运动控制推导奖励函数；在 Isaac Lab 中训练的策略成功通过 sim-to-real 部署到真实世界 Unitree G1 人形机器人
- **重要程度**: 推荐
- **关键技术**: 自动奖励学习, 双层优化, Unitree G1, Isaac Lab
- **链接**: [Research](https://spj.science.org/doi/10.34133/research.1123)

#### Humanoid Whole-Body Locomotion on Narrow Terrain via Dynamic Balance and Reinforcement Learning

- **作者**: 作者不详
- **发表**: arXiv 2025年2月 ([2502.17219](https://arxiv.org/abs/2502.17219))
- **核心贡献**: 基于动态平衡和 RL 的全身运动算法，使人形机器人仅使用本体感受穿越极端地形；在 Unitree H1-2 机器人上部署，成功穿越窄轨道
- **重要程度**: 推荐
- **关键技术**: 窄地形穿越, 动态平衡, 本体感受, Unitree H1
- **链接**: [arXiv](https://arxiv.org/html/2502.17219v2)

### 3.9 工业界应用

#### Figure AI - Natural Humanoid Walk Using Reinforcement Learning

- **机构**: Figure AI
- **发表**: 2025
- **核心贡献**: 使用强化学习训练的端到端神经网络用于人形运动；通过在仿真中的试错教会 Figure 02 人形机器人像人类一样行走
- **重要程度**: 推荐（工业应用）
- **关键技术**: 端到端神经网络, Figure 02, 商业化人形机器人
- **链接**: [Figure AI](https://www.figure.ai/news/reinforcement-learning-walking)

---

## 4. Sim2Real 运动控制

### 4.1 系统性 Sim-to-Real 研究

#### Sim-to-Real Transfer in Deep Reinforcement Learning for Bipedal Locomotion

- **作者**: 作者不详
- **发表**: arXiv 2025年11月 ([2511.06465](https://arxiv.org/abs/2511.06465))
- **核心贡献**: 分析深度强化学习双足运动中 sim-to-real 迁移的关键挑战；识别 sim-to-real 差距的主要来源：机器人动力学、接触建模、状态估计和数值求解器；围绕两种互补哲学构建解决方案：(1) 通过以模型为中心的策略系统改进仿真器的物理保真度来缩小差距；(2) 通过仿真内鲁棒性训练和部署后适应使策略本质上对模型不准确性具有韧性来强化策略
- **重要程度**: 必读
- **关键技术**: Sim-to-Real 分析, 双足运动, 物理保真度
- **链接**: [arXiv](https://arxiv.org/abs/2511.06465)

#### Research Thesis: Sim-to-Real Transfer for Locomotion Tasks on Legged Robots

- **作者**: Luis Scheuch (Hamburg)
- **发表**: 2025年7月
- **核心贡献**: 对腿足机器人 sim-to-real 迁移技术的综合性综述，重点关注双足系统和 RoboCup 中使用的 NAO 平台，分析超过 250 篇论文；域随机化成为主导方法，在超过 80 项调查实施中出现；研究发现成功的 sim-to-real 迁移通常需要组合多种技术，而不是依赖单一方法
- **重要程度**: 必读（综述）
- **关键技术**: Sim-to-Real 综述, 域随机化, NAO, RoboCup
- **链接**: [PDF](https://hulks.de/_files/PA_Luis-Scheuch.pdf)

### 4.2 零样本迁移框架

#### Unified Locomotion Transformer with Simultaneous Sim-to-Real

- **作者**: 作者不详
- **发表**: arXiv 2025年8月 ([2503.08997](https://arxiv.org/abs/2503.08997))
- **核心贡献**: 用于端到端四足运动的统一运动 Transformer（ULT）框架；使用具有因果掩码的 Transformer 架构将教师和学生策略打包在单一网络中，使用强化学习、下一状态-动作预测和动作模仿联合优化，以克服 sim-to-real 差距并实现零样本部署
- **重要程度**: 推荐
- **关键技术**: Transformer, 教师-学生融合, 零样本部署, 端到端四足运动
- **链接**: [arXiv PDF](https://arxiv.org/pdf/2503.08997)

#### Towards bridging the gap: Systematic sim-to-real transfer for diverse legged robots

- **作者**: 作者不详
- **发表**: arXiv 2025年9月 ([2509.06342](https://arxiv.org/abs/2509.06342))
- **核心贡献**: 集成 sim-to-real 强化学习与物理基础能量模型用于永磁同步电机的框架；在三个主要平台上测试并部署到十个额外机器人，展示可靠的策略迁移而无需动态参数随机化；相比最先进方法提高能量效率，ANYmal 的完整运输成本降低 32%（值 1.27）
- **重要程度**: 必读
- **关键技术**: 系统性 Sim-to-Real, 能量模型, 多机器人部署, ANYmal
- **链接**: [arXiv](https://arxiv.org/abs/2509.06342)

### 4.3 域随机化技术

#### Domain Randomization for Legged Robots (综述发现)

- **综述来源**: A Systematic Review of Deep Reinforcement Learning for Legged Robot Locomotion (MDPI 2026)
- **核心发现**: 
  - 分析 27 篇 2018-2025 年的同行评审研究
  - 域随机化和动态适应方法对于缩小仿真到真实世界的差距至关重要
  - 域随机化已在许多研究中广泛使用以实现 RL 策略在腿足机器人上的零样本部署
  - 随机化环境动力学、机器人命令、外部干扰等，以最大程度覆盖真实世界环境
- **重要程度**: 必读（概念）
- **关键技术**: 域随机化（Domain Randomization）, 零样本部署
- **链接**: [MDPI](https://www.mdpi.com/2410-390X/10/1/8)

### 4.4 Sim-to-Real 工具框架

#### Humanoid-Gym: Reinforcement Learning for Humanoid Robot with Zero-Shot Sim2Real Transfer

- **作者**: roboterax
- **发表**: GitHub 项目, arXiv ([2404.05695](https://arxiv.org/abs/2404.05695))
- **核心贡献**: 基于 NVIDIA Isaac Gym 的易用强化学习框架，用于训练人形机器人的运动技能，强调从仿真到真实世界环境的零样本迁移；还集成从 Isaac Gym 到 Mujoco 的 sim-to-sim 框架
- **重要程度**: 推荐（工具）
- **关键技术**: Isaac Gym, 零样本迁移, Sim-to-Sim
- **链接**: [GitHub](https://github.com/roboterax/humanoid-gym)

---

## 5. 最新突破（2024-2026）

### 5.1 Boston Dynamics Atlas + RL

#### Boston Dynamics Atlas Reinforcement Learning Partnership

- **机构**: Boston Dynamics + Robotics and AI Institute (RAI)
- **时间**: 2026年5月
- **核心成果**:
  - Boston Dynamics 和 RAI Institute 合作建立共享强化学习训练管道，用于新型电动 Atlas 机器人构建动态和可泛化的移动操作行为
  - Atlas 展示通过强化学习学习的敏捷和流畅运动，包括慢跑、爬行甚至霹雳舞
  - 使用 RL 学习如何举起重物如冰箱，在仿真中使用 GPU 并行练习数百万小时，变化对象重量、地板摩擦、抓取强度和对象位置
  - 在测试中，Atlas 推举超过 100 磅的负载——超出策略训练的重量范围——无需额外训练即可适应
  - 该行为在 2026 年 1 月 CES 上 Atlas 公开亮相后几周内开发完成
  - 这是 Toyota Research Institute (TRI) 和 Boston Dynamics 之间 AI 研究团队的合作，构建端到端语言条件策略，使 Atlas 能够完成长时域操作任务
- **重要程度**: 必读（工业界最新）
- **关键技术**: 大规模仿真训练, 重物举升, 语言条件策略, 端到端学习
- **链接**: [RAI Institute](https://rai-inst.com/resources/press-release/boston-dynamics-atlas-partnership/) | [Boston Dynamics Blog](https://bostondynamics.com/blog/large-behavior-models-atlas-find-new-footing/)

### 5.2 感知运动（Perceptive Locomotion）

#### PGTT: Phase-Guided Terrain Traversal for Perceptive Legged Locomotion

- **作者**: 作者不详
- **发表**: arXiv 2025年10月 ([2510.18348](https://arxiv.org/abs/2510.18348))
- **核心贡献**: 使用来自 LiDAR 高程映射在线推导的以机器人为中心的高程图作为紧凑地形表示；使用三次 Hermite 样条对每条腿的相位进行编码，其摆动顶点适应局部高度统计；相比最先进基线，PGTT 使穿越成功率提高 7.5%，收敛到强策略的速度快约 2 倍
- **重要程度**: 推荐
- **关键技术**: 相位引导, 高程映射, LiDAR, 地形穿越
- **链接**: [arXiv](https://arxiv.org/html/2510.18348v1) | [GitHub](https://github.com/NtagkasAlex/phase_guided_terrain_traversal)

#### PRIOR: Perceptive Learning for Humanoid Locomotion with Reference Gait Priors

- **作者**: 作者不详
- **发表**: arXiv 2026年3月 ([2603.18979](https://arxiv.org/abs/2603.18979))
- **核心贡献**: 具有参考步态先验的人形运动感知学习
- **重要程度**: 推荐
- **关键技术**: 步态先验, 人形感知运动
- **链接**: [arXiv](https://arxiv.org/html/2603.18979)

#### Hiking in the Wild: A Scalable Perceptive Parkour Framework for Humanoids

- **作者**: 作者不详
- **发表**: arXiv 2026年1月 ([2601.07718](https://arxiv.org/abs/2601.07718))
- **核心贡献**: 可扩展的人形感知跑酷框架
- **重要程度**: 推荐
- **关键技术**: 人形跑酷, 感知运动, 可扩展框架
- **链接**: [arXiv](https://arxiv.org/html/2601.07718)

#### Walking with Terrain Reconstruction: Learning to Traverse Risky Sparse Footholds

- **作者**: 作者不详
- **发表**: arXiv 2024年9月 ([2409.15692](https://arxiv.org/abs/2409.15692))
- **核心贡献**: 基于记忆的地形重建器，利用本体感受和自我中心视觉重建局部地形高程图，包括当前不可见的机器人下方和后方区域；运动策略以本体感受和重建的高程图作为输入
- **重要程度**: 推荐
- **关键技术**: 地形重建, 记忆机制, 稀疏足点
- **链接**: [arXiv](https://arxiv.org/html/2409.15692)

### 5.3 分层强化学习

#### Hierarchical Reinforcement Learning and Value Optimization for Challenging Quadruped Locomotion

- **作者**: 作者不详
- **发表**: arXiv 2025年6月 ([2506.20036](https://arxiv.org/abs/2506.20036))
- **核心贡献**: 分层强化学习框架改善困难地形上的仿真四足运动；高层策略使用低层策略价值函数优化足点目标
- **重要程度**: 推荐
- **关键技术**: 分层 RL, 价值优化, 足点规划
- **链接**: [arXiv](https://arxiv.org/html/2506.20036v1)

#### Hierarchical Reinforcement Learning for Quadrupedal Robots: Efficient Object Manipulation in Constrained Environments

- **作者**: 作者不详
- **发表**: MDPI Sensors 2025 ([论文链接](https://www.mdpi.com/1424-8220/25/5/1565))
- **核心贡献**: 四足机器人的分层强化学习框架，专注于对象操作任务，具有传感器驱动的控制结构，能够应对密集和杂乱环境中的挑战；在使用 NVIDIA Isaac Sim 的仿真中，跨对象-目标距离最高达 10m 实现平均定位误差 11 cm
- **重要程度**: 推荐
- **关键技术**: 分层 RL, 对象操作, Isaac Sim, 四足机器人
- **链接**: [MDPI](https://www.mdpi.com/1424-8220/25/5/1565) | [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11902496/)

### 5.4 数据效率与样本效率

#### PvP: Data-Efficient Humanoid Robot Learning with Proprioceptive-Privileged Contrastive Representations

- **作者**: 作者不详
- **发表**: arXiv 2025年12月 ([2512.13093](https://arxiv.org/abs/2512.13093))
- **核心贡献**: PvP (Proprioceptive-Privileged) 框架通过利用本体感受状态和特权状态之间的互补性来解决 RL 的样本效率挑战，学习紧凑且与任务相关的潜在表示，以实现更快、更稳定的策略学习
- **重要程度**: 推荐
- **关键技术**: 数据效率, 对比学习, 本体感受-特权表示
- **链接**: [arXiv](https://arxiv.org/abs/2512.13093)

---

## 6. 关键技术方法

### 6.1 教师-学生蒸馏（Teacher-Student Distillation）

#### 概念与方法

- **基本思路**: 首先在仿真中使用特权信息训练教师策略，然后通过蒸馏技术将知识转移到学生策略，使学生能够仅使用有限感官信息生成动作
- **两种主要方法**:
  1. **两阶段方法**: Distillation-PPO (D-PPO) 使用两阶段框架，在完全可观察 MDP 中训练教师策略，蒸馏方法将特权信息转换为潜在特征或动作
  2. **并发学习**: 并发教师-学生强化学习架构，在 RL 范式下同时训练教师和学生策略网络，而不是传统的顺序方法

#### 关键论文

**CTS: Concurrent Teacher-Student Reinforcement Learning for Legged Locomotion**
- **发表**: ResearchGate 2024
- **关键技术**: 并发训练, 教师-学生架构
- **链接**: [ResearchGate](https://www.researchgate.net/publication/383934038_CTS_Concurrent_Teacher-Student_Reinforcement_Learning_for_Legged_Locomotion)

**Distillation-PPO: A Novel Two-Stage Reinforcement Learning Framework for Humanoid Robot Perceptive Locomotion**
- **发表**: arXiv 2025年3月 ([2503.08299](https://arxiv.org/abs/2503.08299))
- **关键技术**: 两阶段蒸馏, PPO, 人形感知运动
- **链接**: [arXiv](https://arxiv.org/html/2503.08299v1)

### 6.2 对抗运动先验（Adversarial Motion Priors - AMP）

#### Learning Multi-Skill Legged Locomotion Using Conditional Adversarial Motion Priors

- **作者**: 作者不详
- **发表**: arXiv 2025年9月 ([2509.21810](https://arxiv.org/abs/2509.21810))
- **核心贡献**: 使用条件对抗运动先验学习多技能腿足运动
- **重要程度**: 推荐
- **关键技术**: 条件 AMP, 多技能学习
- **链接**: [arXiv](https://arxiv.org/abs/2509.21810) | [arXiv HTML](https://arxiv.org/html/2509.21810)

#### Parkour Learning for Quadrupeds via Terrain-Conditional Adversarial Motion Priors

- **作者**: 作者不详
- **发表**: MDPI Applied Sciences 2025 ([论文链接](https://www.mdpi.com/2076-3417/16/7/3448))
- **核心贡献**: 通过地形条件对抗运动先验学习四足跑酷
- **重要程度**: 推荐
- **关键技术**: 地形条件 AMP, 四足跑酷
- **链接**: [MDPI](https://www.mdpi.com/2076-3417/16/7/3448)

### 6.3 Transformer 在运动控制中的应用

#### 关键进展（2024-2025）

- **Real-world humanoid locomotion with reinforcement learning** (Science Robotics 2024): 因果 Transformer 用于人形运动，零样本部署
- **Accelerating Transformers in Online RL** (2025): "Accelerator" 框架预训练 Transformer，减少训练时间达 2 倍，将所需回放缓冲区大小减少至 10-20k
- **TOP-ERL** (2025): Transformer-based Off-Policy Episodic RL，使用基于 Transformer 的评论家架构和 n-step 回报估计

**重要程度**: 推荐  
**关键技术**: Causal Transformer, Online RL, Off-Policy Learning

### 6.4 课程学习（Curriculum Learning）

#### 在运动控制中的应用

- **地形课程**: 逐渐增加地形难度
- **障碍密度课程**: 在 LocoMamba 等工作中使用
- **自适应课程**: 根据策略性能调整任务难度
- **多阶段课程**: Gait-Conditioned RL 中的多阶段步态训练

**重要程度**: 必读（基础技术）  
**相关论文**: 多篇（见上文具体论文）

### 6.5 高程映射（Elevation Mapping）

#### 技术概述

- **作用**: 将感知信息（LiDAR/深度相机）转换为机器人局部框架中的地形高程图
- **优势**: 紧凑的地形表示，适合作为 RL 策略输入
- **实现**: 
  - GPU 加速的高程映射用于运动和导航
  - 机器人中心高程图，来自 LiDAR 在线推导
  - 点云到高程图的转换

**重要程度**: 必读（感知运动基础）  
**相关论文**: PGTT, Attention-Based Map Encoding 等

---

## 7. 训练框架与工具

### 7.1 NVIDIA Isaac 系列

#### Isaac Gym

- **特点**: 高性能基于 GPU 的物理仿真，用于机器人学习
- **性能**: 
  - ANYmal 不到 2 分钟训练
  - Ant 环境 20 秒实现高性能运动
  - Humanoid 4 分钟
  - 在单个 NVIDIA A100 GPU 上达到 540K 环境步/秒
- **开源项目**: [IsaacGymEnvs](https://github.com/isaac-sim/IsaacGymEnvs) | [legged_gym](https://github.com/leggedrobotics/legged_gym)
- **重要程度**: 必读（工具）

#### Isaac Lab

- **特点**: 构建在 NVIDIA Isaac Sim 平台上的轻量级参考应用，专为大规模机器人学习优化
- **优势**: 
  - 利用基于 GPU 的并行化进行大规模并行物理仿真
  - 高保真物理
  - 域随机化功能
  - 零样本部署到物理机器人
- **教程**: [NVIDIA 官方教程](https://developer.nvidia.com/blog/closing-the-sim-to-real-gap-training-spot-quadruped-locomotion-with-nvidia-isaac-lab/)
- **性能**: 在 NVIDIA RTX A6000 GPU 上约 90,000 帧/秒训练
- **重要程度**: 必读（工具）

### 7.2 开源训练库

#### RSL RL (ETH Zurich)

- **来源**: ETH Zurich Robotic Systems Lab
- **用途**: RL 算法实现，与 legged_gym 配合使用
- **特点**: 生产级 PPO 实现
- **链接**: 包含在 legged_gym 项目中

#### Unitree RL Gym

- **来源**: Unitree Robotics
- **特点**: 
  - 使用 gym 仿真环境让机器人交互并找到最大化设计奖励的策略
  - 包括 rsl_rl 用于 RL 算法实现
  - MuJoCo 用于仿真
  - unitree_sdk2_python 用于硬件部署
- **支持机器人**: G1, Go2, B2, H1+
- **链接**: [GitHub](https://github.com/unitreerobotics/unitree_rl_gym) | [Awesome Unitree Robots](https://github.com/shaoxiang/awesome-unitree-robots)
- **重要程度**: 推荐（工具）

### 7.3 仿真平台对比

#### MuJoCo

- **优势**: 准确的物理模拟，广泛用于 RL 研究
- **应用**: Whole-Body MPC, 多个开源项目
- **集成**: Isaac Lab 支持 sim-to-sim (Isaac Gym → MuJoCo)

#### PyBullet

- **特点**: 开源，易用
- **性能**: 控制器在 Webots 中达到 94.6% 成功率，在 PyBullet 中达到 91.2%

#### Webots

- **应用**: 跨仿真器评估
- **特点**: ROS 集成良好

---

## 8. 综述与资源

### 8.1 必读综述论文

1. **A Systematic Review of Deep Reinforcement Learning for Legged Robot Locomotion** (MDPI 2026)
   - 分析 27 篇 2018-2025 年研究
   - 链接: [MDPI](https://www.mdpi.com/2410-390X/10/1/8)

2. **Imitation Learning for Legged Robot Locomotion: A Survey** (Frontiers 2025年10月)
   - 分析 35 篇关键研究
   - 链接: [Frontiers](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2025.1678567/abstract)

3. **Deep Reinforcement Learning for Robotics: A Survey of Real-World Successes** (Annual Review 2025年7月)
   - 关注 DRL 在机器人领域的真实世界成功
   - 链接: [Annual Reviews](https://www.annualreviews.org/content/journals/10.1146/annurev-control-030323-022510)

4. **Sim-to-Real Transfer for Locomotion Tasks on Legged Robots** (2025)
   - 分析超过 250 篇论文
   - 链接: [PDF](https://hulks.de/_files/PA_Luis-Scheuch.pdf)

### 8.2 GitHub 资源集合

1. **awesome-humanoid-robot-learning**
   - 链接: [GitHub](https://github.com/YanjieZe/awesome-humanoid-robot-learning)

2. **awesome-isaac-gym**
   - 链接: [GitHub](https://github.com/robotlearning123/awesome-isaac-gym)

3. **awesome-rl-for-legged-locomotion**
   - 链接: [GitHub](https://github.com/apexrl/awesome-rl-for-legged-locomotion)

4. **awesome-unitree-robots**
   - 链接: [GitHub](https://github.com/shaoxiang/awesome-unitree-robots)

5. **awesome-rl-robotics**
   - 链接: [GitHub](https://github.com/fan-ziqi/awesome-rl-robotics)

---

## 9. 核心发现与趋势总结

### 9.1 技术趋势

1. **RL + MPC/WBC 融合成为主流**: 结合模型控制的可解释性与 RL 的适应性
2. **Transformer 架构兴起**: 因果 Transformer 用于处理历史信息和长时域决策
3. **零样本 Sim-to-Real 成为标准**: 通过域随机化、大规模并行仿真实现
4. **感知运动控制进展**: 从盲运动到基于视觉/LiDAR 的地形感知运动
5. **从单一技能到多技能统一策略**: 步态条件控制、多技能学习框架

### 9.2 关键技术组合

成功的运动控制 RL 系统通常组合：
- **训练框架**: Isaac Gym/Lab 大规模并行仿真
- **算法**: PPO (主流) + 教师-学生蒸馏
- **Sim-to-Real**: 域随机化 + 自适应控制 + 高保真仿真
- **感知**: 高程映射 + 深度相机/LiDAR
- **控制架构**: 分层控制或端到端学习

### 9.3 研究热点（2025-2026）

1. 人形机器人全身控制与 loco-manipulation
2. 极限运动（跑酷、跳跃、攀爬）
3. 野外环境的鲁棒性
4. 数据效率与样本效率提升
5. 与大型行为模型（LBM）、视觉-语言模型的融合（但本调研排除纯 VLA）

### 9.4 主要研究机构

- **ETH Zurich (RSL)**: ANYmal 系列，legged_gym
- **MIT**: RMA, 敏捷运动
- **UC Berkeley**: AMP, 人形控制
- **NVIDIA**: Isaac 平台
- **Boston Dynamics**: Atlas RL 应用
- **CMU / Deepak Pathak 组**: Extreme Parkour
- **Unitree**: 商业机器人 + RL 应用

---

## 10. 推荐学习路径

### 初学者
1. 阅读 **Learning to Walk in Minutes** 理解大规模并行训练
2. 实践 **legged_gym** 环境
3. 学习 **域随机化** 基础概念

### 进阶研究者
1. 深入 **RMA** 理解在线适应
2. 研究 **Extreme Parkour** 学习敏捷控制
3. 探索 **教师-学生蒸馏** 框架
4. 实验 **Transformer** 架构在运动控制中的应用

### 工程实践
1. 掌握 **Isaac Lab** 训练流程
2. 理解 **RL + MPC/WBC** 融合架构
3. 学习 **感知运动控制**（高程映射 + 视觉）
4. 研究商业案例（Unitree, Boston Dynamics）

---

**注**: 本报告基于 2026 年 5 月 31 日的搜索结果编制，涵盖截至 2026 年初的最新研究进展。所有论文标题保持英文原文，方便检索。
