# 强化学习调研参考资料

本目录包含针对"从零学习强化学习、通关马里奥/星之卡比游戏"目标的深度调研结果。

## 📁 文件说明

### 1. papers.md - 核心论文清单
**内容**：按主题分类的强化学习重要论文
- RL 基础理论（Bellman 方程、Sutton & Barto 教材）
- Q-Learning 与值函数方法
- DQN 及其变体（Double DQN, Dueling DQN, Rainbow）
- 策略梯度方法（REINFORCE, A3C, PPO, TRPO）
- 连续控制方法（SAC, TD3）
- 基于模型的 RL（World Models）
- AlphaGo/AlphaZero 系列
- Decision Transformer 与离线 RL
- RLHF（人类反馈强化学习）
- 游戏 AI（Atari, Procgen）
- 2024-2026 最新突破（Disco RL 等）
- 多智能体强化学习（MARL）

**特点**：
- 每篇论文包含：标题、作者、发表年份、重要程度、简介、链接
- 标注"必读"、"推荐"、"进阶"三个级别
- 提供针对不同目标的阅读路线建议

### 2. resources.md - 开源资源和工具
**内容**：学习和实践 RL 的最佳资源
- **学习资源**：
  - 经典书籍（英文+中文）
  - 在线课程（Stanford, 清华, 上交, David Silver 等）
  - 博客和在线教程
- **RL 框架对比**：
  - Stable-Baselines3（最易用）
  - CleanRL（最易学习算法细节）
  - RLlib（最适合大规模训练）
  - 详细的性能对比和选择建议
- **游戏环境**：
  - Gymnasium（标准环境）
  - Stable-Retro（1000+ 经典游戏）
  - Procgen（泛化测试基准）
- **马里奥和卡比项目**：
  - gym-super-mario-bros 环境详解
  - 6个马里奥开源项目（含代码链接）
  - PyBoy-RL（唯一的卡比项目）
- **学习路径**：
  - 完全新手路线
  - 通关马里奥的4阶段方案
  - 通关星之卡比的建议
- **FAQ**：常见问题解答

**特点**：
- 实用性强，直接可用
- 包含代码示例
- 详细的框架对比表格

### 3. sota-2025.md - 2025-2026 前沿动态
**内容**：最新的研究突破和趋势
- **重大突破**：
  - Disco RL（AI 自动发现算法，Nature 2025）
- **SOTA 算法**：
  - 连续控制领域最新算法（MAD-TD, SimBaV2, MR.Q, XQC, CrossQ）
- **RLHF 与 LLM**：
  - 异步 RLHF（速度提升 40-70%）
  - 统一的在线/离线方法
  - 2025 年发展趋势
- **Decision Transformer**：
  - LLM 作为决策 Transformer
  - 离线 RL 最新进展
- **多智能体 RL**：
  - MARL 2024 教材
  - 最新论文和应用
- **研究趋势总结**：
  - 自动化算法发现
  - RL + LLM 融合
  - 样本效率提升
  - 泛化能力研究
- **2026 展望**：值得关注的方向

**特点**：
- 信息截至 2026 年 5 月
- 包含具体性能数据
- 提供论文链接和 GitHub 仓库

## 🎯 使用建议

### 完全新手（零基础）
1. 先看 `resources.md` 的学习路径章节
2. 选一本中文书开始（推荐《蘑菇书》或《动手学强化学习》）
3. 安装 Stable-Baselines3，运行简单示例
4. 看 `papers.md` 中标记"必读"的基础论文

### 目标：通关马里奥
1. 阅读 `resources.md` 第4节的马里奥项目
2. 安装 gym-super-mario-bros 环境
3. 参考 PyTorch 官方教程开始实践
4. 学习 `papers.md` 中的 DQN 系列和 PPO
5. 应用 `sota-2025.md` 中的最新技巧优化

### 目标：通关星之卡比
1. 先掌握马里奥（资源更丰富）
2. 研究 PyBoy-RL 项目
3. 可能需要自己设计奖励函数
4. 借鉴 Procgen 的泛化技术

### 追踪前沿研究
1. 定期查看 `sota-2025.md` 推荐的资源
2. 关注顶会（NeurIPS, ICML, ICLR）
3. 订阅 arXiv 的 cs.LG 和 cs.AI
4. 关注 Papers with Code 的 RL 板块

## 📊 核心统计

调研覆盖：
- **论文数量**：50+ 篇核心论文
- **开源项目**：20+ 个（包括框架、环境、游戏项目）
- **学习资源**：10+ 本书籍，15+ 门课程
- **时间跨度**：1992-2026（从 Q-Learning 到 Disco RL）

重点领域：
- ✅ DQN 及变体（Rainbow 等）
- ✅ 策略梯度（PPO, TRPO, SAC）
- ✅ 游戏 RL（Atari, 马里奥, 卡比）
- ✅ RLHF（LLM 训练）
- ✅ 2024-2026 最新突破
- ✅ 实用工具和框架

## 🔗 快速链接

### 必读论文
- [DQN Nature 2015](https://www.nature.com/articles/nature14236)
- [PPO](https://arxiv.org/abs/1707.06347)
- [SAC](https://arxiv.org/abs/1801.01290)
- [Sutton & Barto 教材](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf)

### 必用工具
- [Stable-Baselines3](https://github.com/DLR-RM/stable-baselines3)
- [gym-super-mario-bros](https://github.com/Kautenja/gym-super-mario-bros)
- [Gymnasium](https://gymnasium.farama.org/)

### 必看教程
- [动手学强化学习](https://hrl.boyuai.com/)
- [Easy RL（蘑菇书）](https://datawhalechina.github.io/easy-rl/)
- [PyTorch 马里奥教程](https://docs.pytorch.org/tutorials/intermediate/mario_rl_tutorial.html)

### 追踪前沿
- [Papers with Code - RL](https://paperswithcode.com/sota)
- [Disco RL (2025)](https://github.com/google-deepmind/disco_rl)
- [awesome-RLHF](https://github.com/opendilab/awesome-RLHF)

## 📝 更新记录

- **2026-05-31**: 初始版本完成
  - 完成论文清单（50+ 篇）
  - 完成资源整理（框架、环境、项目）
  - 完成 2025-2026 前沿动态追踪
  - 整理马里奥/卡比相关项目

## 🤝 贡献

本调研基于 2026 年 5 月 31 日的网络搜索结果。建议：
- 每季度更新一次 `sota-2025.md`
- 关注顶会论文更新 `papers.md`
- 发现新的优质项目时更新 `resources.md`

## 📌 注意事项

1. **论文链接**：大部分论文提供了 arXiv 或官方链接，部分可能需要学术访问权限
2. **代码实践**：建议在 GPU 环境下训练，某些项目可能需要较长时间
3. **版本兼容**：注意 Python、PyTorch、Gymnasium 等的版本兼容性
4. **星之卡比**：相关资源较少，可能需要更多自主研究

## 🎓 致谢

本调研参考了以下来源：
- arXiv、Nature、Science 等学术期刊
- GitHub 开源社区
- Stanford、清华、上交等高校课程
- OpenAI、DeepMind、Anthropic 等机构的研究
- Medium、Papers with Code 等技术博客

---

**祝学习顺利，早日通关马里奥和星之卡比！** 🎮🍄👾
