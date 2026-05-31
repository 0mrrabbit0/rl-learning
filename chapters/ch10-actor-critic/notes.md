# 第十章：Actor-Critic 方法

**状态**：📝 待学习

**学习时间**：预计 2 周

---

## 学习目标

- [ ] 理解 Actor-Critic 架构
- [ ] 理解 Advantage 函数的作用
- [ ] 掌握 A2C（Advantage Actor-Critic）算法
- [ ] 理解 GAE（Generalized Advantage Estimation）
- [ ] 对比 REINFORCE 和 A2C

---

## 核心概念

### Actor-Critic 架构

<!-- 记录你的理解 -->

### Advantage 函数 A(s, a)

<!-- 记录 A(s, a) = Q(s, a) - V(s) 的直觉理解 -->

### A2C（Advantage Actor-Critic）

<!-- 记录算法流程和理解 -->

### A3C（Asynchronous Advantage Actor-Critic）

<!-- 记录算法特点 -->

### GAE（Generalized Advantage Estimation）

<!-- 记录 GAE 的作用 -->

---

## 数学基础补充

### 偏差-方差权衡（Bias-Variance Tradeoff）

<!-- 记录你的理解 -->

---

## 代码练习

### 练习1：实现 A2C 算法

**文件**：`exercises/a2c.py`

**要求**：
- 实现 Actor 和 Critic 网络
- 在 CartPole 或 LunarLander 中训练
- 可视化 Actor 和 Critic 的损失

**进度**：❌ 未完成

---

### 练习2：Advantage 估计实验

**文件**：`exercises/advantage_estimation.py`

**要求**：
- 实现不同的 Advantage 估计方法
- 对比性能

**进度**：❌ 未完成

---

### 练习3：REINFORCE vs A2C

**文件**：`exercises/reinforce_vs_a2c.py`

**要求**：
- 对比 REINFORCE 和 A2C 的训练曲线
- 分析方差和收敛速度的差异

**进度**：❌ 未完成

---

## 实验结果

### A2C 训练过程

<!-- 记录实验结果 -->

### REINFORCE vs A2C 对比

<!-- 对比两者的性能 -->

---

## 思考题

1. Actor-Critic 结合了哪些优势？
   - 

2. Advantage 函数为什么重要？
   - 

3. Critic 的学习率如何影响训练？
   - 

---

## 学习笔记

<!-- 记录你的学习心得、疑问、灵感 -->

---

## 参考资料

- 《动手学强化学习》第 X 章
- Sutton & Barto 第 13 章
- A3C 论文：Mnih et al., 2016

---

**学习日期**：

**完成日期**：
