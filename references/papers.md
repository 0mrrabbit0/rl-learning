# 强化学习核心论文清单

本文档整理了强化学习领域最重要的论文，按主题分类。每篇论文标注了重要程度：
- **必读**: 领域奠基性工作，必须理解
- **推荐**: 重要算法和方法，建议阅读
- **进阶**: 前沿研究，深入学习时参考

---

## 1. RL 基础理论

### 1.1 经典教材和理论基础

**Reinforcement Learning: An Introduction (Second Edition)**
- 作者: Richard S. Sutton, Andrew G. Barto
- 出版: MIT Press, 2018 (第二版)
- 重要程度: **必读**
- 简介: 强化学习领域的标准教科书，系统介绍了 Bellman 方程、值函数、马尔可夫决策过程等核心概念
- 链接: [免费在线版本](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf)
- 备注: Bellman 方程由 Richard Bellman 在1950年代发展，是 RL 的数学基础

**Simple Statistical Gradient-Following Algorithms for Connectionist Reinforcement Learning**
- 作者: Ronald J. Williams
- 发表: Machine Learning, Volume 8, pages 229-256, 1992
- 重要程度: **必读**
- 简介: REINFORCE 算法的原始论文，提出了策略梯度方法的基本框架
- 链接: [Springer](https://link.springer.com/article/10.1007/BF00992696)

---

## 2. Q-Learning 与值函数方法

### 2.1 Q-Learning 原始论文

**Q-learning**
- 作者: Christopher J. C. H. Watkins, Peter Dayan
- 发表: Machine Learning, Volume 8, pages 279–292, 1992
- 重要程度: **必读**
- 简介: Q-learning 算法的正式发表论文（基于 Watkins 1989 年博士论文），证明了算法收敛性
- 链接: [PDF](https://link.springer.com/content/pdf/10.1007/BF00992698.pdf)

---

## 3. 深度 Q 网络 (DQN) 及其变体

### 3.1 原始 DQN

**Playing Atari with Deep Reinforcement Learning**
- 作者: Volodymyr Mnih, Koray Kavukcuoglu, et al.
- 发表: arXiv:1312.5602, 2013 (NIPS Deep Learning Workshop)
- 重要程度: **必读**
- 简介: 首次将深度学习与 Q-learning 结合，直接从像素学习玩 Atari 游戏
- 链接: [arXiv](https://arxiv.org/abs/1312.5602)

**Human-level control through deep reinforcement learning**
- 作者: Mnih, V., Kavukcuoglu, K., Silver, D., et al.
- 发表: Nature 518, 529–533, 2015
- 重要程度: **必读**
- 简介: DQN 的 Nature 版本，引入目标网络(target network)稳定训练，在49个 Atari 游戏达到人类水平
- 链接: [Nature](https://www.nature.com/articles/nature14236)

### 3.2 DQN 改进方法

**Deep Reinforcement Learning with Double Q-learning**
- 作者: Hado van Hasselt, Arthur Guez, David Silver
- 发表: arXiv:1509.06461, 2015 (AAAI 2016)
- 重要程度: **推荐**
- 简介: Double DQN，通过解耦动作选择和评估来减少 Q 值过估计
- 链接: [arXiv](https://arxiv.org/abs/1509.06461)

**Dueling Network Architectures for Deep Reinforcement Learning**
- 作者: Ziyu Wang, et al.
- 发表: arXiv:1511.06581, 2016 (ICML 2016)
- 重要程度: **推荐**
- 简介: Dueling DQN，将 Q 函数分解为状态值函数和优势函数，提升泛化能力
- 链接: [arXiv](https://arxiv.org/abs/1511.06581) | [ICML Proceedings](https://proceedings.mlr.press/v48/wangf16.pdf)

**Rainbow: Combining Improvements in Deep Reinforcement Learning**
- 作者: Matteo Hessel, et al.
- 发表: arXiv:1710.02298, 2017 (AAAI 2018)
- 重要程度: **推荐**
- 简介: 结合 Double DQN、Dueling DQN、优先经验回放等6种改进，达到当时最佳性能
- 链接: [arXiv](https://arxiv.org/abs/1710.02298)

---

## 4. 策略梯度方法

### 4.1 Actor-Critic 方法

**Asynchronous Methods for Deep Reinforcement Learning**
- 作者: Volodymyr Mnih, et al.
- 发表: arXiv:1602.01783, 2016 (ICML 2016)
- 重要程度: **必读**
- 简介: 提出 A3C (Asynchronous Advantage Actor-Critic)，使用异步并行训练提升效率
- 链接: [arXiv](https://arxiv.org/abs/1602.01783) | [PDF](http://proceedings.mlr.press/v48/mniha16.pdf)

### 4.2 策略优化方法

**Trust Region Policy Optimization**
- 作者: John Schulman, Sergey Levine, Pieter Abbeel, Michael Jordan, Philipp Moritz
- 发表: arXiv:1502.05477, 2015 (ICML 2015)
- 重要程度: **必读**
- 简介: TRPO，通过信赖域方法保证策略改进的单调性，适用于连续控制任务
- 链接: [arXiv](https://arxiv.org/abs/1502.05477) | [PMLR](http://proceedings.mlr.press/v37/schulman15.pdf)

**Proximal Policy Optimization Algorithms**
- 作者: John Schulman, et al.
- 发表: arXiv:1707.06347, 2017
- 重要程度: **必读**
- 简介: PPO，结合 TRPO 的稳定性和一阶优化的简单性，成为最流行的 RL 算法之一
- 链接: [arXiv](https://arxiv.org/abs/1707.06347)

---

## 5. 连续控制与 Off-Policy 方法

### 5.1 Soft Actor-Critic

**Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor**
- 作者: Tuomas Haarnoja, et al.
- 发表: arXiv:1801.01290, 2018 (ICML 2018)
- 重要程度: **必读**
- 简介: SAC，基于最大熵强化学习框架，在连续控制任务上达到 SOTA，样本效率高且稳定
- 链接: [arXiv](https://arxiv.org/abs/1801.01290) | [PMLR](https://proceedings.mlr.press/v80/haarnoja18b/haarnoja18b.pdf)

**Soft Actor-Critic Algorithms and Applications**
- 作者: Tuomas Haarnoja, et al.
- 发表: arXiv:1812.05905, 2018
- 重要程度: **推荐**
- 简介: SAC 的扩展版本，展示了在多个机器人任务上的应用
- 链接: [arXiv](https://arxiv.org/abs/1812.05905)

### 5.2 其他 Off-Policy 方法

**Addressing Function Approximation Error in Actor-Critic Methods**
- 作者: Scott Fujimoto, et al.
- 发表: arXiv:1802.09477, 2018 (ICML 2018)
- 重要程度: **推荐**
- 简介: TD3 (Twin Delayed DDPG)，通过双 Q 网络和延迟策略更新解决 Actor-Critic 的过估计问题
- 链接: [arXiv](https://arxiv.org/abs/1802.09477)

---

## 6. 基于模型的强化学习

**World Models**
- 作者: David Ha, Jürgen Schmidhuber
- 发表: arXiv:1803.10122, 2018
- 重要程度: **推荐**
- 简介: 训练神经网络学习环境的压缩表示，agent 甚至可以在"梦境"中训练并迁移到真实环境
- 链接: [arXiv](https://arxiv.org/abs/1803.10122) | [交互式网站](https://worldmodels.github.io/)
- 架构: VAE + MDN-RNN + 控制器

---

## 7. AlphaGo/AlphaZero 系列

**Mastering the game of Go with deep neural networks and tree search**
- 作者: David Silver, et al.
- 发表: Nature 529, 484–489, 2016
- 重要程度: **必读**
- 简介: AlphaGo，结合深度学习和蒙特卡洛树搜索，首次在围棋上击败人类世界冠军
- 链接: [Nature](https://www.nature.com/articles/nature16961)

**Mastering the game of Go without human knowledge**
- 作者: David Silver, et al.
- 发表: Nature 550, 354–359, 2017
- 重要程度: **必读**
- 简介: AlphaGo Zero，完全通过自我对弈学习，无需人类数据，性能超越所有前代版本
- 链接: [Nature](https://www.nature.com/articles/nature24270)

**A general reinforcement learning algorithm that masters chess, shogi, and Go through self-play**
- 作者: David Silver, et al.
- 发表: Science, 2018
- 重要程度: **必读**
- 简介: AlphaZero，从零开始在24小时内掌握围棋、国际象棋和将棋，达到超人水平
- 链接: [Science](https://www.science.org/doi/10.1126/science.aar6404) | [arXiv](https://arxiv.org/abs/1712.01815)

---

## 8. 决策 Transformer 与离线 RL (2020-2024)

**Decision Transformer: Reinforcement Learning via Sequence Modeling**
- 作者: Lili Chen, et al.
- 发表: NeurIPS 2021
- 重要程度: **推荐**
- 简介: 将 RL 重新表述为序列建模问题，使用 Transformer 架构进行离线强化学习
- 资源: [GitHub - awesome-decision-transformer](https://github.com/opendilab/awesome-decision-transformer)

**Feedback Decision Transformer: Offline Reinforcement Learning With Feedback**
- 作者: 待补充
- 发表: IEEE 2024
- 重要程度: **进阶**
- 简介: 结合反馈机制的决策 Transformer，提升离线 RL 性能

---

## 9. 人类反馈强化学习 (RLHF) (2024-2025)

**Asynchronous RLHF: Faster and More Efficient Off-Policy RL for Language Models**
- 作者: 待补充
- 发表: arXiv:2410.18252, 2024 (ICLR 2025)
- 重要程度: **推荐**
- 简介: 异步 RLHF 使 LLM 训练速度提升 40-70%，Online DPO 对 off-policy 数据最稳健
- 链接: [arXiv](https://arxiv.org/abs/2410.18252)

**A Unified Approach to Online and Offline RLHF**
- 作者: 待补充
- 发表: ICLR 2025
- 重要程度: **进阶**
- 简介: 统一在线和离线 RLHF 方法，强调奖励校准的重要性

---

## 10. 游戏 AI 与通用智能

### 10.1 Atari 游戏

参见 DQN 系列论文（第3节）

### 10.2 Procgen 基准

**Leveraging Procedural Generation to Benchmark Reinforcement Learning**
- 作者: Karl Cobbe, et al.
- 发表: arXiv:1912.01588, 2019 (ICML 2020)
- 重要程度: **推荐**
- 简介: Procgen 包含16个程序生成的游戏环境，用于测试样本效率和泛化能力
- 链接: [arXiv](https://arxiv.org/abs/1912.01588) | [GitHub](https://github.com/openai/procgen)

---

## 11. 最新突破 (2024-2026)

### 11.1 AI 自动发现算法

**Discovering state-of-the-art reinforcement learning algorithms**
- 作者: David Silver 团队, Google DeepMind
- 发表: Nature, 2025
- 重要程度: **必读**
- 简介: Disco RL - 机器自动发现的 RL 算法，在 Atari 等基准测试上超越所有人工设计算法
- 链接: [GitHub](https://github.com/google-deepmind/disco_rl)

### 11.2 2026 年前沿算法

根据 [Antonin Raffin 的综述](https://araffin.github.io/slides/advances-rl-sota-2026/)，连续控制领域的最新算法包括:

- **MAD-TD**: Model-augmented data stabilizes high update ratio rl (2025)
- **SimBaV2**: Hyperspherical normalization for scalable deep reinforcement learning (2025)
- **MR.Q**: Towards general-purpose model-free reinforcement learning (2025)
- **XQC**: Well-conditioned Optimization Accelerates Deep Reinforcement Learning (2026)
- **CrossQ**: Batch normalization in deep reinforcement learning for greater sample efficiency (2024)

---

## 12. 多智能体强化学习 (MARL)

**Multi-Agent Reinforcement Learning: Foundations and Modern Approaches**
- 作者: Stefano V. Albrecht, Filippos Christianos, Lukas Schäfer
- 出版: MIT Press, 2024
- 重要程度: **推荐**
- 简介: 2024年出版的 MARL 权威教材，系统介绍多智能体 RL 的基础和现代方法
- 链接: [官方网站](https://www.marl-book.com/)

**Advances in Multi-agent Reinforcement Learning: Persistent Autonomy and Robot Learning Lab Report 2024**
- 发表: arXiv:2412.21088, 2024
- 重要程度: **进阶**
- 简介: 2024年 MARL 领域最新进展综述
- 链接: [arXiv](https://arxiv.org/abs/2412.21088)

---

## 13. 综合资源

- **Papers with Code - RL SOTA**: https://paperswithcode.com/sota - 追踪各任务的 SOTA 方法
- **awesome-RLHF**: https://github.com/opendilab/awesome-RLHF - RLHF 论文和资源汇总
- **awesome-decision-transformer**: https://github.com/opendilab/awesome-decision-transformer - Decision Transformer 资源
- **MARL-Papers**: https://github.com/LantaoYu/MARL-Papers - 多智能体 RL 论文列表

---

## 阅读建议

### 入门路线（从零开始）
1. 先读 Sutton & Barto 教材的前几章，理解 MDP、Bellman 方程、值函数等基本概念
2. 学习经典算法：Q-Learning → DQN → Double/Dueling DQN
3. 理解策略梯度：REINFORCE → A3C → PPO
4. 掌握连续控制：SAC, TD3

### 马里奥/游戏 AI 路线
1. 理解 DQN 系列（Nature 2015 论文）
2. 学习 Rainbow 的各种技巧
3. 实践：从 gym-super-mario-bros 环境开始
4. 进阶：研究 Procgen 环境的泛化技术

### 前沿研究路线
1. Decision Transformer（离线 RL + Transformer）
2. RLHF（LLM 训练的核心技术）
3. Disco RL（AI 自动发现算法）
4. World Models（基于模型的 RL）

---

---

## 14. 具身智能与机器人 RL

### 14.1 Foundation Models for Robotics

**RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control**
- 作者: Google DeepMind
- 发表: arXiv, 2023
- 重要程度: **必读**
- 简介: 视觉-语言-动作（VLA）模型，将网络知识迁移到机器人控制，在未见场景中性能从32%提升到62%
- 链接: [项目页面](https://robotics-transformer2.github.io/) | [DeepMind Blog](https://deepmind.google/blog/rt-2-new-model-translates-vision-and-language-into-action/)

**Foundation Models in Robotics: Applications, Challenges, and the Future**
- 作者: Roya Firoozi, Johnathan Tucker, et al.
- 发表: International Journal of Robotics Research, 2025
- 重要程度: **必读**
- 简介: 机器人基础模型的综合综述，涵盖世界模型学习、生成学习和多模态融合
- 链接: [SAGE Journals](https://journals.sagepub.com/doi/full/10.1177/02783649241281508)

**World Model for Robot Learning: A Comprehensive Survey**
- 作者: 待补充
- 发表: arXiv:2605.00080, 2026
- 重要程度: **必读**
- 简介: 机器人学习的世界模型综合综述，包括 World-Gymnast 和 PlayWorld 等最新工作，证明视频世界模型内的 RL 可以超越软件模拟器
- 链接: [arXiv](https://arxiv.org/html/2605.00080v1)

**GEN-1: Scaling Embodied Foundation Models to Mastery**
- 作者: Generalist AI
- 发表: Blog Post, 2026
- 重要程度: **推荐**
- 简介: 包括预训练、后训练、RL、多模态引导等创新，生产级成功率平均99%
- 链接: [Generalist AI Blog](https://generalistai.com/blog/apr-02-2026-GEN-1)

### 14.2 Sim2Real 迁移

**Humanoid-Gym: Reinforcement Learning for Humanoid Robot with Zero-Shot Sim2Real Transfer**
- 作者: 待补充
- 发表: arXiv:2404.05695, 2024
- 重要程度: **必读**
- 简介: 集成 Isaac Gym 到 MuJoCo 的 sim-to-sim 框架，验证训练策略的鲁棒性和泛化性，实现零样本 Sim2Real 迁移
- 链接: [arXiv](https://arxiv.org/html/2404.05695v1) | [GitHub](https://github.com/roboterax/humanoid-gym)

**Safe Continual Domain Adaptation after Sim2Real Transfer**
- 作者: 待补充
- 发表: arXiv:2503.10949, 2025
- 重要程度: **推荐**
- 简介: 结合安全 RL 和持续学习，在域随机化仿真下实现安全的部署时策略适应
- 链接: [arXiv](https://arxiv.org/abs/2503.10949)

### 14.3 机器人操作（Dexterous Manipulation）

**Precise and Dexterous Robotic Manipulation via Human-in-the-Loop Reinforcement Learning**
- 作者: 待补充
- 发表: Science Robotics, 2025
- 重要程度: **必读**
- 简介: 人在环路 RL 系统，在1-2.5小时真实世界训练内实现精确装配、动态操作和双臂协调，成功率提升2倍
- 链接: [Science Robotics](https://www.science.org/doi/10.1126/scirobotics.ads5033)

**GR-RL: Going Dexterous and Precise for Long-Horizon Robotic Manipulation**
- 作者: 待补充
- 发表: arXiv:2512.01801, 2025
- 重要程度: **推荐**
- 简介: 首个能够自主系鞋带的学习策略（83.3%成功率），将 VLA 策略转化为长时域灵巧操作专家
- 链接: [arXiv](https://arxiv.org/abs/2512.01801)

**Scaffolding Dexterous Manipulation with Vision-Language Models**
- 作者: 待补充
- 发表: arXiv:2506.19212, 2026
- 重要程度: **推荐**
- 简介: 无需人类演示或手工奖励，在仿真中训练残差 RL 策略，实现稳健的真实世界灵巧操作
- 链接: [arXiv](https://arxiv.org/abs/2506.19212)

### 14.4 运动控制（Locomotion）

**Learning-based Legged Locomotion: State of the Art and Future Perspectives**
- 作者: Sehoon Ha, Joonho Lee, Michiel van de Panne, et al.
- 发表: International Journal of Robotics Research, 2025
- 重要程度: **必读**
- 简介: 基于学习的腿式运动现状和未来展望的权威综述
- 链接: [SAGE Journals](https://journals.sagepub.com/doi/10.1177/02783649241312698)

**Deep Reinforcement Learning for Robotic Bipedal Locomotion: A Brief Survey**
- 作者: 待补充
- 发表: Artificial Intelligence Review, 2025
- 重要程度: **推荐**
- 简介: 系统分类双足运动的深度 RL 框架，组织为端到端和分层控制方案
- 链接: [Springer](https://link.springer.com/article/10.1007/s10462-025-11451-z)

**A Systematic Review of Deep Reinforcement Learning for Legged Robot Locomotion**
- 作者: 待补充
- 发表: MDPI, 2026
- 重要程度: **推荐**
- 简介: 分析2018-2025年间27篇研究，涵盖无模型、基于模型、分层和混合 DRL 框架
- 链接: [MDPI](https://www.mdpi.com/2410-390X/10/1/8)

### 14.5 综合资源

- **awesome-isaac-gym**: https://github.com/robotlearning123/awesome-isaac-gym - Isaac Gym 资源汇总
- **awesome-humanoid-robot-learning**: https://github.com/YanjieZe/awesome-humanoid-robot-learning - 人形机器人学习论文（持续更新 2025-2026）
- **Embodied_AI_Paper_List**: https://github.com/HCPLab-SYSU/Embodied_AI_Paper_List - 具身 AI 论文列表（2025 综述）
- **Awesome-Robotics-Manipulation**: https://github.com/BaiShuanghao/Awesome-Robotics-Manipulation - 机器人操作论文和代码

---

**更新日期**: 2026-05-31  
**维护**: 基于网络搜索整理，建议定期更新
