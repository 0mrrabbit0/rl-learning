# 第十一章：PPO 和 TRPO

**状态**：📝 待学习

**学习时间**：预计 2-3 周

---

## 学习目标

- [ ] 理解信赖域方法的动机
- [ ] 理解 TRPO 的核心思想
- [ ] 掌握 PPO 算法
- [ ] 理解 Clip 目标函数的作用
- [ ] 在复杂环境中训练 PPO

---

## 核心概念

### 信赖域方法（Trust Region Methods）

<!-- 记录你的理解 -->

### TRPO（Trust Region Policy Optimization）

<!-- 记录算法原理 -->

### PPO（Proximal Policy Optimization）

<!-- 记录算法流程和理解 -->

### Clip 目标函数

<!-- 记录 Clip 机制的作用 -->

### PPO 的工程实现技巧

<!-- 记录实际训练中的技巧 -->

---

## 数学基础补充

### KL 散度（Kullback-Leibler Divergence）

<!-- 记录 KL 散度的直觉理解 -->

### 重要性采样比率（Importance Sampling Ratio）

<!-- 记录 π_new(a|s) / π_old(a|s) 的理解 -->

### 约束优化

<!-- 记录你的理解 -->

---

## 代码练习

### 练习1：实现 PPO 算法

**文件**：`exercises/ppo.py`

**要求**：
- 实现完整的 PPO 算法
- 在 BipedalWalker 或其他连续控制环境中训练
- 实现 Clip 目标函数

**进度**：❌ 未完成

---

### 练习2：Clip 范围实验

**文件**：`exercises/ppo_clip_experiment.py`

**要求**：
- 调整 Clip 范围（ε），观察影响
- 绘制不同 ε 值的学习曲线

**进度**：❌ 未完成

---

### 练习3：PPO vs A2C

**文件**：`exercises/ppo_vs_a2c.py`

**要求**：
- 对比 PPO 和 A2C 的训练稳定性
- 分析 PPO 的优势

**进度**：❌ 未完成

---

## 实验结果

### PPO 训练过程

<!-- 记录实验结果 -->

### Clip 范围的影响

<!-- 记录实验结果 -->

### PPO vs A2C 对比

<!-- 对比稳定性和性能 -->

---

## 思考题

1. 为什么需要信赖域方法？
   - 

2. PPO 如何用 Clip 简化 TRPO？
   - 

3. PPO 为什么在实践中如此流行？
   - 

---

## 学习笔记

<!-- 记录你的学习心得、疑问、灵感 -->

---

## 参考资料

- 《动手学强化学习》第 X 章
- PPO 论文：Schulman et al., 2017
- TRPO 论文：Schulman et al., 2015
- Stable-Baselines3 PPO 实现

---

**学习日期**：

**完成日期**：
