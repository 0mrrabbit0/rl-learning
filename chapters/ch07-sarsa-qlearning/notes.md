# 第七章：Sarsa 和 Q-learning

**状态**：📝 待学习

**学习时间**：预计 1-2 周

---

## 学习目标

- [ ] 理解动作价值函数（Q 函数）
- [ ] 掌握 Sarsa 算法（On-Policy）
- [ ] 掌握 Q-learning 算法（Off-Policy）
- [ ] 理解 On-Policy 和 Off-Policy 的区别
- [ ] 对比 Sarsa 和 Q-learning 的行为差异

---

## 核心概念

### 动作价值函数 Q(s, a)

<!-- 记录你的理解 -->

### Sarsa 算法（On-Policy TD Control）

<!-- 记录算法流程和理解 -->

### Q-learning 算法（Off-Policy TD Control）

<!-- 记录算法流程和理解 -->

### On-Policy vs Off-Policy

<!-- 记录你的理解 -->

### Expected Sarsa

<!-- 记录你的理解 -->

### Double Q-learning

<!-- 记录你的理解和解决的问题 -->

---

## 数学基础补充

### 最大化操作

<!-- 记录对 max_a Q(s', a) 的理解 -->

---

## 代码练习

### 练习1：实现 Sarsa 算法

**文件**：`exercises/sarsa.py`

**要求**：
- 在网格世界中实现 Sarsa
- 可视化学习到的 Q 值和策略

**进度**：❌ 未完成

---

### 练习2：实现 Q-learning 算法

**文件**：`exercises/qlearning.py`

**要求**：
- 在网格世界中实现 Q-learning
- 可视化学习到的 Q 值和策略

**进度**：❌ 未完成

---

### 练习3：Cliff Walking 对比实验

**文件**：`exercises/cliff_walking.py`

**要求**：
- 在 Cliff Walking 环境中对比 Sarsa 和 Q-learning
- 观察两者的路径差异（保守 vs 激进）
- 绘制学习曲线

**进度**：❌ 未完成

---

### 练习4：实现 Double Q-learning

**文件**：`exercises/double_qlearning.py`

**要求**：
- 实现 Double Q-learning
- 验证其解决最大化偏差的效果

**进度**：❌ 未完成

---

## 实验结果

### Sarsa vs Q-learning 在 Cliff Walking

<!-- 记录实验结果，对比路径和性能 -->

### Q 值可视化

<!-- 粘贴 Q 值热力图 -->

---

## 思考题

1. Sarsa 和 Q-learning 的更新规则有什么区别？
   - 

2. 为什么 Sarsa 在 Cliff Walking 中表现得更"保守"？
   - 

3. 什么是最大化偏差？Double Q-learning 如何解决？
   - 

---

## 学习笔记

<!-- 记录你的学习心得、疑问、灵感 -->

---

## 参考资料

- 《动手学强化学习》第 X 章
- Sutton & Barto 第 6 章

---

**学习日期**：

**完成日期**：
