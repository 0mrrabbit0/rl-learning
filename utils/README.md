# 通用工具代码

本目录存放在多个章节或项目中会用到的通用工具代码。

## 文件说明

### `plotting.py`
可视化工具函数：
- 绘制学习曲线
- 绘制价值函数热力图
- 绘制策略箭头图
- 动画生成

### `env_wrappers.py`
环境包装器：
- 图像预处理
- 帧跳跃（Frame Skip）
- 帧堆叠（Frame Stack）
- 奖励归一化

### `replay_buffer.py`
经验回放缓冲区实现：
- 标准经验回放
- 优先级经验回放

### `logger.py`
训练日志记录：
- TensorBoard 集成
- WandB 集成
- 本地日志文件

### `metrics.py`
评估指标计算：
- 平均奖励
- 成功率
- Episode 长度统计

---

## 使用示例

```python
# 导入工具函数
from utils.plotting import plot_learning_curve
from utils.env_wrappers import make_atari_env

# 创建包装后的环境
env = make_atari_env('PongNoFrameskip-v4')

# 绘制学习曲线
plot_learning_curve(rewards, save_path='results/learning_curve.png')
```

---

## 待实现

随着学习进展，逐步添加工具函数：

- [ ] 基础绘图函数
- [ ] 环境包装器
- [ ] 经验回放缓冲区
- [ ] 日志系统
- [ ] 评估工具

---

学习过程中，遇到重复使用的代码片段，可以提取到这里作为通用工具。
