# 强化学习开源资源和工具

本文档整理了学习和实践强化学习的最佳资源，包括课程、书籍、框架、环境和开源项目。

---

## 1. 学习资源

### 1.1 经典书籍

#### 英文书籍

**Reinforcement Learning: An Introduction (2nd Edition)**
- 作者: Richard S. Sutton, Andrew G. Barto
- 出版: MIT Press, 2018
- 简介: RL 领域的圣经，必读教材
- 特点: 理论扎实，循序渐进，免费在线版
- 链接: [免费在线版](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf)

**Multi-Agent Reinforcement Learning: Foundations and Modern Approaches**
- 作者: Stefano V. Albrecht, Filippos Christianos, Lukas Schäfer
- 出版: MIT Press, 2024
- 简介: 多智能体 RL 的权威教材，2024年12月出版
- 链接: [官网](https://www.marl-book.com/)

#### 中文书籍

**《Easy RL：强化学习教程》（蘑菇书🍄）**
- 作者: Datawhale 团队
- 发布: 开源项目
- 简介: 整合李宏毅、周博磊老师课程内容，共13章，适合中文学习者入门
- 特点: 通俗易懂，配有代码实现
- 链接: 
  - [在线阅读](https://datawhalechina.github.io/easy-rl/)
  - [GitHub](https://github.com/datawhalechina/easy-rl)

**《动手学强化学习》**
- 作者: 张伟楠（上海交通大学）等
- 简介: 分为基础篇、进阶篇和前沿篇，注重代码实践，配合"动手学强化学习"在线教程
- 链接: [在线教程](https://hrl.boyuai.com/)

**《深度强化学习》**
- 作者: 王树森、黎彧君、张志华
- 出版: 电子工业出版社，2021年6月
- 简介: 以简明风格介绍深度强化学习基础和重要算法，2022年2月开放免费下载
- 特点: 包含详细的实现细节

**《Reinforcement Learning for Sequential Decision and Optimal Control》**
- 作者: 李升波（清华大学）
- 简介: 系统介绍用于动态系统决策与控制的强化学习方法，适合工程应用
- 特点: 理论与实际应用结合

### 1.2 在线课程

#### 国际课程

**Stanford CS234: Reinforcement Learning**
- 讲师: Emma Brunskill
- 时间: Winter 2026
- 简介: 斯坦福大学的 RL 本科/研究生课程，涵盖核心挑战包括泛化和探索
- 链接: [课程网站](https://web.stanford.edu/class/cs234/)

**Stanford CS224R: Deep Reinforcement Learning**
- 时间: Spring 2025
- 简介: 深度强化学习专题课程
- 链接: [2025 Lecture 1](https://www.youtube.com/watch?v=EvHRQhMX7_w)

**Stanford XCS234: Reinforcement Learning**
- 简介: Stanford Online 提供的在线 RL 课程
- 链接: [Stanford Online](https://online.stanford.edu/courses/xcs234-reinforcement-learning)

#### 中国高校课程

**清华大学：Reinforcement Learning (Fall 2025)**
- 简介: 本科生级别的强化学习课程，涵盖 MAB、MDP、planning、on-policy/off-policy 学习和深度学习最新发展
- 链接: [课程网站](https://coai.cs.tsinghua.edu.cn/Courses/RL2025/_site/)

**上海交通大学：SJTU RL Course**
- 讲师: 张伟楠
- 时间: 2024年秋季
- 简介: 2024年现场授课视频在 Bilibili 发布（9月7日起）
- 链接: [课程网站](https://wnzhang.net/teaching/sjtu-rl-2024/)

#### 其他优质课程

**UCL Course on RL (David Silver)**
- 讲师: David Silver (DeepMind/Google)
- 简介: 经典的 RL 课程，被广泛推荐
- 特点: 讲解清晰，理论深入

**李宏毅《深度强化学习》**
- 简介: 台湾大学李宏毅老师的课程，中文授课，通俗易懂
- 平台: YouTube、Bilibili

**周博磊《强化学习纲要》**
- 简介: 系统性的 RL 课程，适合进阶学习

### 1.3 博客和在线资源

**Lil'Log - Policy Gradient Algorithms**
- 作者: Lilian Weng
- 简介: 深入解析策略梯度算法
- 链接: [博客文章](https://lilianweng.github.io/posts/2018-04-08-policy-gradient/)

**Spinning Up in Deep RL (OpenAI)**
- 简介: OpenAI 提供的深度 RL 教育资源，包含算法解释和代码实现
- 链接: [Spinning Up](https://spinningup.openai.com/)

**The AI Epiphany**
- 简介: YouTube 频道，包含 AlphaGo Zero、AlphaZero 等论文解读
- 链接: [AlphaGo/AlphaZero 解读](https://www.classcentral.com/course/youtube-deepmind-s-alphago-zero-and-alphazero-rl-paper-explained-127004)

---

## 2. RL 框架和库

### 2.1 主流框架对比

| 框架 | 语言 | 特点 | 适用场景 | 维护状态 |
|------|------|------|----------|----------|
| **Stable-Baselines3** | Python/PyTorch | 易用、可靠、文档完善 | 快速原型开发、单机训练 | 活跃 |
| **CleanRL** | Python/PyTorch | 单文件实现、易理解 | 研究、学习算法细节 | 活跃 |
| **RLlib** | Python | 分布式、可扩展 | 大规模训练、多智能体 | 活跃 |
| **Tianshou** | Python/PyTorch | 模块化、高效 | 研究和生产 | 活跃 |

### 2.2 详细介绍

#### Stable-Baselines3 (SB3)

**简介**: PyTorch 版本的 RL 算法可靠实现，注重易用性、可靠性和可复现性

**特点**:
- 需要 Python 3.10+
- 提供 DQN, PPO, A2C, SAC, TD3, DDPG 等主流算法
- 文档完善，社区活跃
- 50% 的试验在基准测试中达到超人性能（相比 RLlib 和 Tianshou 的 <15%）

**适合**:
- 快速应用标准算法到单机任务
- 初学者和实践者

**链接**:
- [GitHub](https://github.com/DLR-RM/stable-baselines3)
- [文档](https://stable-baselines3.readthedocs.io/)
- [项目展示](https://stable-baselines3.readthedocs.io/en/master/misc/projects.html)

#### CleanRL

**简介**: 高质量的单文件 RL 算法实现，具有研究友好特性

**特点**:
- 非模块化设计（不作为库导入）
- 每个算法独立的单文件实现（PPO, DQN, C51, DDPG, TD3, SAC, PPG）
- 以代码重复为代价，使所有实现细节易于理解
- 适合深入学习算法原理

**适合**:
- 研究人员
- 想要理解算法内部机制的学习者

**链接**: [GitHub](https://github.com/vwxyzjn/cleanrl)

#### RLlib (Ray)

**简介**: Ray 项目的一部分，专注于可扩展的分布式 RL

**特点**:
- 支持从多核机器到大型集群的扩展
- 适合大规模 RL 工作负载
- 支持多智能体 RL
- 性能：<15% 试验达到超人性能（低于 SB3）

**适合**:
- 大规模训练
- 分布式计算
- 多智能体 RL

**注意**: 相比 SB3 和 CleanRL，在标准基准测试上的超人性能达成率较低

**链接**: [Isaac Lab RL Frameworks 对比](https://isaac-sim.github.io/IsaacLab/main/source/overview/reinforcement-learning/rl_frameworks.html)

#### Tianshou

**简介**: 模块化的高效 RL 库

**性能**: <15% 试验达到超人性能

**适合**: 研究和生产环境

### 2.3 选择建议

**如果你想快速开始**: 使用 **Stable-Baselines3**
- 最直接的路径
- 文档最完善
- 社区最活跃

**如果你想深入学习算法**: 使用 **CleanRL**
- 代码清晰易读
- 单文件实现便于理解
- 适合研究和教学

**如果你需要大规模训练**: 使用 **RLlib**
- 分布式计算能力强
- 适合多智能体场景

---

## 3. 游戏和仿真环境

### 3.1 Gymnasium (OpenAI Gym 继任者)

**简介**: OpenAI Gym 的维护分支，RL 环境的标准接口

**特点**:
- 标准化的环境 API
- 包含经典控制、Atari 游戏等环境
- 与大多数 RL 库兼容

**链接**: 
- [官方文档](https://gymnasium.farama.org/)
- [GitHub](https://github.com/Farama-Foundation/Gymnasium)

### 3.2 Stable-Retro

**简介**: OpenAI Retro 的维护分支，将经典游戏转换为 Gymnasium 环境

**特点**:
- 支持约1000款经典游戏
- 平台: Sega Genesis, Master System, NES, SNES, Game Boy, Game Gear, GBC, GBA, TurboGrafx
- 使用 Libretro API 的各种模拟器
- 集成工具：轻松创建存档点、找到内存位置、设计场景

**用途**:
- RL 算法研究
- 泛化能力研究（类似概念但不同外观的游戏间泛化）

**链接**:
- [官方文档](https://stable-retro.farama.org/)
- [GitHub](https://github.com/Farama-Foundation/stable-retro)

### 3.3 Procgen Benchmark

**简介**: OpenAI 的16个程序生成类游戏环境，用于测试泛化能力

**特点**:
- 16个简单易用的程序生成环境
- 可生成不同的训练集和测试集
- 运行速度比 Gym Retro 快 4 倍以上
- 随机化设计，无法记忆动作序列

**研究发现**:
- agents 在几乎所有环境中都严重过拟合小训练集
- 某些情况下需要多达 10,000 个关卡才能缩小泛化差距

**论文**: "Leveraging Procedural Generation to Benchmark Reinforcement Learning" (arXiv:1912.01588)

**链接**:
- [OpenAI 博客](https://openai.com/index/procgen-benchmark/)
- [GitHub](https://github.com/openai/procgen)
- [训练代码](https://github.com/openai/train-procgen)

---

## 4. 马里奥和星之卡比项目

### 4.1 马里奥环境

#### gym-super-mario-bros

**简介**: Super Mario Bros 和 Super Mario Bros 2 (Lost Levels) 的 OpenAI Gym 接口

**特点**:
- 使用 nes-py 模拟器
- 默认256个离散动作，可用 JoypadSpace 简化
- 提供 RIGHT_ONLY, SIMPLE_MOVEMENT, COMPLEX_MOVEMENT 三种动作集
- 只发送可获得奖励的游戏帧，跳过过场动画和加载画面

**安装**: `pip install gym-super-mario-bros`

**基础用法**:
```python
import gymnasium as gym
from nes_py.wrappers import JoypadSpace
import gym_super_mario_bros
from gym_super_mario_bros.actions import SIMPLE_MOVEMENT

env = gym.make('SuperMarioBros-v0', render_mode='human')
env = JoypadSpace(env, SIMPLE_MOVEMENT)

# 训练循环
done = True
for step in range(5000):
    if done:
        state = env.reset()
    state, reward, done, info = env.step(env.action_space.sample())
    env.render()

env.close()
```

**链接**:
- [PyPI](https://pypi.org/project/gym-super-mario-bros/)
- [GitHub](https://github.com/Kautenja/gym-super-mario-bros)
- [教程](https://www.statworx.com/en/content-hub/blog/using-reinforcement-learning-to-play-super-mario-bros-on-nes-using-tensorflow)
- [DI-engine 文档](https://opendilab.github.io/DI-engine/13_envs/gym_super_mario_bros.html)

### 4.2 马里奥开源项目

**PyTorch 官方教程: Train a Mario-playing RL Agent**
- 简介: PyTorch 官方的马里奥 RL 教程
- 链接: [PyTorch Tutorials](https://docs.pytorch.org/tutorials/intermediate/mario_rl_tutorial.html)

**super-mario-bros-reinforcement-learning**
- 作者: yumouwei
- 简介: 使用 Stable-Baselines3 和 gym-super-mario-bros 环境，实现自定义观察方法（从 RAM 读取）
- 链接: [GitHub](https://github.com/yumouwei/super-mario-bros-reinforcement-learning)

**mario-ai (Deep Q-Learning + Spatial Transformer)**
- 作者: aleju
- 简介: 使用深度 Q-learning 和 Spatial Transformer，仅从原始像素训练玩 Super Mario World 第一关
- 链接: [GitHub](https://github.com/aleju/mario-ai)

**Super-Mario-RL (Dueling DQN)**
- 作者: jiseongHAN
- 简介: 使用 Dueling DQN 训练 agent 通关 Super Mario Bros
- 链接: [GitHub](https://github.com/jiseongHAN/Super-Mario-RL)

**super-mario-rl**
- 作者: vivek3141
- 简介: 深度 RL 和 Python 学习原版 Super Mario Bros
- 链接: [GitHub](https://github.com/vivek3141/super-mario-rl)

**Super-Mario-Reinforcement-Learning (TF-Agents)**
- 作者: james94
- 简介: 使用 TensorFlow 2.0 和 TF-Agents 开发的 RL 应用
- 链接: [GitHub](https://github.com/james94/Super-Mario-Reinforcement-Learning)

### 4.3 星之卡比项目

#### PyBoy-RL (马里奥 + 卡比)

**简介**: 使用 PyBoy 模拟器的 RL 项目，训练 agent 玩 GameBoy 游戏

**支持游戏**:
- Super Mario Land (超级马里奥大陆)
- Kirby's Dream Land (星之卡比梦之泉)

**特点**:
- 支持 GameBoy 平台
- 使用 PyBoy 模拟器
- 可训练 agent 玩两款经典游戏

**链接**:
- [GitHub](https://github.com/lixado/PyBoy-RL)
- [主程序](https://github.com/lixado/PyBoy-RL/blob/main/main.py)

**备注**: 这是目前找到的唯一针对星之卡比的 RL 开源项目，相比马里奥项目较少

---

## 5. 其他实用工具

### 5.1 可视化和调试

**TensorBoard**
- 用途: 训练过程可视化
- 集成: 大多数 RL 框架都支持

**Weights & Biases (wandb)**
- 用途: 实验跟踪、可视化、协作
- 特点: 云端存储，团队协作

### 5.2 环境包装器

**nes-py**
- 简介: NES 模拟器的 Python 接口
- 用途: 创建自定义 NES 游戏环境

**PyBoy**
- 简介: GameBoy 模拟器
- 用途: GameBoy 游戏的 RL 环境

---

## 6. 学习路径建议

### 6.1 完全新手（零基础）

1. **理论基础**:
   - 阅读 Sutton & Barto 前3-4章
   - 或学习《蘑菇书》（中文更友好）

2. **编程实践**:
   - 安装 Stable-Baselines3
   - 在 CartPole 等简单环境上运行示例代码
   - 理解 observation, action, reward, done

3. **第一个项目**:
   - 使用 SB3 的 DQN 训练 CartPole
   - 使用 PPO 训练 LunarLander

4. **进阶**:
   - 尝试 Atari 游戏（如 Breakout, Pong）
   - 学习调参和性能优化

### 6.2 目标：通关马里奥

**阶段1: 环境熟悉**
- 安装 gym-super-mario-bros
- 运行随机 agent，观察环境
- 理解状态空间、动作空间、奖励设计

**阶段2: 基础训练**
- 使用 SB3 的 PPO 或 DQN
- 参考 PyTorch 官方教程
- 从简单关卡开始（World 1-1）

**阶段3: 优化改进**
- 尝试不同的观察方式（像素 vs RAM）
- 调整奖励函数（鼓励向右移动、惩罚停滞）
- 使用帧跳跃（frame skip）提升效率
- 尝试 Rainbow DQN 的各种技巧

**阶段4: 泛化研究**
- 训练能玩多个关卡的 agent
- 研究迁移学习
- 尝试 Procgen 风格的泛化技术

**推荐参考项目**:
- yumouwei/super-mario-bros-reinforcement-learning (SB3)
- PyTorch 官方教程 (基础实现)
- jiseongHAN/Super-Mario-RL (Dueling DQN)

### 6.3 目标：通关星之卡比

**挑战**:
- 相关开源项目较少
- 环境搭建可能更复杂

**建议路径**:
1. 先掌握马里奥（经验更丰富）
2. 使用 PyBoy-RL 作为起点
3. 可能需要自己构建奖励函数和状态表示
4. 借鉴马里奥项目的经验

**替代方案**:
- 使用 Stable-Retro 支持的其他 Game Boy 游戏练手
- 先在其他横版卷轴游戏上验证方法

---

## 7. 2024-2026 新工具和框架

### 7.1 LLM 与 RL 结合

**Pretrained LLM as Decision Transformer**
- 简介: 使用 LoRA 适配的预训练 LLM 作为 Decision Transformer 用于离线 RL（如量化交易）
- 时间: 2024
- 链接: [arXiv 2411.17900](https://ideas.repec.org/p/arx/papers/2411.17900.html)

### 7.2 RLHF 工具

**awesome-RLHF**
- 简介: RLHF 相关论文、代码、数据集的精选列表
- 链接: [GitHub](https://github.com/opendilab/awesome-RLHF)

**Online Iterative RLHF**
- 简介: 2025年 RLHF 的主要发展方向，持续收集反馈和更新模型

### 7.3 研究工具

**Disco RL**
- 简介: Google DeepMind 的自动发现 RL 算法工具
- 时间: 2025
- 链接: [GitHub](https://github.com/google-deepmind/disco_rl)

---

## 8. 社区和论坛

**Reddit**
- r/reinforcementlearning
- r/MachineLearning

**Discord/Slack**
- Hugging Face Discord (有 RL 频道)
- OpenAI Community

**GitHub Discussions**
- Stable-Baselines3 Discussions
- CleanRL Discussions

**论文追踪**
- [Papers with Code - RL](https://paperswithcode.com/area/playing-games)
- arXiv: cs.LG, cs.AI (设置关键词提醒)

---

## 9. 常见问题 (FAQ)

**Q1: 我该选择哪个 RL 框架？**
- 新手/快速原型: Stable-Baselines3
- 学习算法细节: CleanRL
- 大规模/分布式: RLlib

**Q2: 为什么我的 agent 训练很慢？**
- 检查是否使用了 GPU（如果算法支持）
- 使用向量化环境（多个环境并行）
- 调整 batch size 和 update frequency
- 考虑使用更高效的算法（如 PPO vs A2C）

**Q3: 如何选择算法？**
- 离散动作 + 单机: DQN, Rainbow
- 连续动作: PPO, SAC, TD3
- 样本效率优先: SAC, TD3
- 稳定性优先: PPO
- 多智能体: 查阅 MARL 文献

**Q4: 马里奥训练需要多久？**
- 简单关卡（1-1）: 几小时到一天（取决于硬件和算法）
- 多个关卡: 可能需要数天
- 建议使用 GPU 加速

**Q5: 为什么我的 agent 表现不稳定？**
- 尝试多个随机种子
- 调整学习率（通常降低）
- 使用 PPO 等更稳定的算法
- 检查奖励函数设计

---

---

## 10. 具身智能（Embodied AI）资源

### 10.1 仿真平台

#### Isaac Gym / Isaac Lab (NVIDIA)

**简介**: GPU 加速的高性能物理仿真，专为机器人学习设计

**特点**:
- 端到端 GPU 流水线，支持数千并行环境
- 基于 PhysX 的刚体物理仿真
- Python API 直接访问仿真数据
- Isaac Lab 是 Isaac Sim 上的统一机器人学习框架

**适用场景**:
- 大规模并行 RL 训练
- 人形/四足机器人运动控制
- Sim2Real 迁移研究

**链接**:
- [Isaac Lab 文档](https://isaac-sim.github.io/IsaacLab/main/)
- [Isaac Gym GitHub](https://github.com/isaac-sim/IsaacGymEnvs)
- [awesome-isaac-gym](https://github.com/robotlearning123/awesome-isaac-gym)

#### MuJoCo (与具身智能集成)

**Sim2Sim 验证**: 
- Humanoid-Gym 项目集成 Isaac Gym → MuJoCo 的 sim-to-sim 框架
- 训练后策略在 MuJoCo 中验证，确保鲁棒性和泛化性

**链接**:
- [Humanoid-Gym GitHub](https://github.com/roboterax/humanoid-gym)

#### 其他具身智能仿真器

**Habitat**
- 简介: Facebook AI Research 的3D具身 AI 平台
- 特点: 真实场景3D扫描，视觉导航标准基准
- 链接: [Habitat 官网](https://aihabitat.org/)

**AI2-THOR**
- 简介: AI2 的交互式3D环境
- 特点: 丰富室内场景和可交互对象
- 链接: [AI2-THOR 官网](https://ai2thor.allenai.org/)

**SAPIEN**
- 简介: 通用物理仿真平台
- 特点: 支持精细交互和接触
- 链接: [SAPIEN 官网](https://sapien.ucsd.edu/)

**RoboCasa**
- 简介: 大规模机器人操作模拟基准
- 特点: 丰富厨房和家居场景

**ManiSkill3**
- 简介: GPU 并行化机器人仿真和渲染
- 特点: 2025年发布，用于通用具身 AI

### 10.2 开源项目

#### Humanoid-Gym
- **简介**: 人形机器人 RL，零样本 Sim2Real 迁移
- **特点**: Isaac Gym 训练 + MuJoCo 验证
- **技术**: PPO, Domain Randomization
- **链接**: [GitHub](https://github.com/roboterax/humanoid-gym)

#### RLinf
- **简介**: 具身和代理 AI 的 RL 基础设施
- **特点**: 统一训练框架，支持 PPO, GRPO, SAC，易扩展到多 GPU
- **链接**: [GitHub](https://github.com/RLinf/RLinf)

#### awesome-humanoid-robot-learning
- **简介**: 人形机器人学习论文列表（持续更新 2025-2026）
- **内容**: 最新论文追踪，包括运动控制、操作、Foundation Models
- **链接**: [GitHub](https://github.com/YanjieZe/awesome-humanoid-robot-learning)

#### Awesome-Robotics-Manipulation
- **简介**: 机器人操作综合资源
- **内容**: 论文、代码、网站
- **链接**: [GitHub](https://github.com/BaiShuanghao/Awesome-Robotics-Manipulation)

#### Dexterous-Manipulation
- **简介**: 灵巧操作资源精选
- **链接**: [GitHub](https://github.com/kingchou007/Dexterous-Manipulation)

### 10.3 Benchmark 和数据集

#### EmbodiedBench
- **简介**: 多模态大语言模型视觉驱动具身智能体基准
- **评估**: 6项能力 - 任务解决、常识推理、指令理解、空间感知、视觉感知、长时域规划
- **链接**: [项目页面](https://embodiedbench.github.io/)

#### Open X-Embodiment
- **简介**: 跨具身机器人学习数据集和 RT-X 模型
- **链接**: [arXiv](https://arxiv.org/html/2310.08864v5)

#### EmbodiedCity
- **简介**: 开放城市环境基准
- **特点**: 评估感知、空间推理、长时域规划

### 10.4 学习资源和课程

#### 中文资源

**知乎专栏**
- "具身智能：从理论、技术到实战，第四章：决策与学习：强化学习"
- 链接: [知乎](https://zhuanlan.zhihu.com/p/1965009593273947755)

**中国工程科学期刊**
- "具身智能发展趋势与展望" - 郑南宁院士团队
- 链接: [PDF](https://www.engineering.org.cn/sscae/EN/PDF/1183710675747795398)

**量子位智库**
- "中国具身智能创投报告"
- 链接: [量子位](https://www.qbitai.com/2025/06/296384.html)

**清华大学研究**
- "Embodied AI: From LLMs to World Models"
- 链接: [PDF](https://mn.cs.tsinghua.edu.cn/xinwang/PDF/papers/2025_Embodied%20AI%20from%20LLMs%20to%20World%20Models.pdf)

#### 英文课程和教程

**CMU 16-831: Statistical Techniques in Robotics**
- 简介: 机器人统计技术，包含 RL 和机器人控制

**Berkeley CS287: Advanced Robotics**
- 简介: 高级机器人学，包括深度 RL 在机器人中的应用

#### Workshop 和会议

**Embodied AI Workshop (CVPR 2026)**
- 简介: 将于 CVPR 2026（丹佛）举办
- 主题: RL、模型预测控制在具身 AI 中的新应用
- 链接: [Workshop 页面](https://embodied-ai.org/cvpr2026/)

**Embodied World Models Workshop**
- 简介: 探索生成建模、RL、计算机视觉和机器人的交叉
- 链接: [Workshop 页面](https://embodied-world-models.github.io/)

### 10.5 综述论文和报告

**A Survey of Embodied Artificial Intelligence Data Engineering**
- 年份: 2025
- 链接: [PDF](https://airs.cuhk.edu.cn/sites/default/files/2025-06/Survey_Arxiv.pdf)

**Aligning Cyber Space with Physical World: A Comprehensive Survey on Embodied AI**
- 年份: 2024
- 链接: [arXiv](https://arxiv.org/html/2407.06886v8)

**A Review of Embodied Intelligence Systems: Three-Layer Framework**
- 年份: 2025
- 链接: [Frontiers](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2025.1668910/full)

**Large Model Empowered Embodied AI: Decision-Making and Embodied Learning**
- 年份: 2025
- 链接: [arXiv](https://arxiv.org/html/2508.10399v1)

**The Duality of Generative AI and RL in Robotics: A Review**
- 年份: 2025
- 简介: 综述245篇论文，将 Transformer 和 Diffusion 架构集成到 RL
- 链接: [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S1566253525010656)

### 10.6 实用工具和框架

#### RL 框架与具身智能集成

根据 [Isaac Lab RL Frameworks 对比](https://isaac-sim.github.io/IsaacLab/main/source/overview/reinforcement-learning/rl_frameworks.html):

**Stable-Baselines3**
- 适合: 快速原型开发
- 性能: 50% 基准达到超人性能
- 集成: 与 Isaac Lab, PyBullet 良好兼容

**RLlib**
- 适合: 大规模分布式训练，多智能体
- 集成: 支持多种仿真器

**CleanRL**
- 适合: 研究和学习算法细节
- 特点: 单文件实现，易理解

#### 可视化和调试

**Isaac Sim Visualization**
- 内置高质量渲染和调试工具

**Rerun.io**
- 多模态数据可视化（点云、轨迹、图像等）
- 适合具身 AI 调试

### 10.7 学习路径建议

#### 从游戏 RL 到具身智能 RL

**额外需要学习的知识**:
1. **机器人学基础**: 运动学、动力学、坐标变换
2. **Sim2Real 技术**: 域随机化、系统辨识、感知差距
3. **连续控制算法**: PPO, SAC, TD3（如果之前主要做离散控制）
4. **多模态学习**: 视觉-语言-动作融合
5. **安全约束**: Safe RL, 约束优化

**推荐学习顺序**:
1. **阶段1**: 机器人学基础 + 熟悉仿真平台（PyBullet → MuJoCo → Isaac Gym）
2. **阶段2**: 连续控制 RL（在 MuJoCo 经典任务上练手）+ Sim2Real 技术
3. **阶段3**: 选择方向深入（运动控制 / 灵巧操作 / VLA）
4. **阶段4**: 跟踪前沿研究，参与开源项目

**推荐项目**:
- 初级: PyBullet 机器人臂抓取
- 中级: Isaac Gym 四足机器人 + Sim2Sim 验证
- 高级: 复现 Humanoid-Gym 或 GR-RL

### 10.8 社区和资源追踪

**GitHub Collections**
- awesome-isaac-gym
- awesome-humanoid-robot-learning
- Embodied_AI_Paper_List

**顶会和期刊**
- CoRL (Conference on Robot Learning)
- ICRA (International Conference on Robotics and Automation)
- IROS (International Conference on Intelligent Robots and Systems)
- RSS (Robotics: Science and Systems)
- IJRR (International Journal of Robotics Research)

**arXiv 订阅**
- cs.RO (Robotics)
- cs.LG (Machine Learning)
- cs.AI (Artificial Intelligence)

**中国资源**
- 知乎「具身智能」话题
- 量子位、机器之心等媒体的具身智能专题

---

**更新日期**: 2026-05-31  
**维护**: 基于最新网络搜索整理，建议关注各项目 GitHub 获取最新更新
