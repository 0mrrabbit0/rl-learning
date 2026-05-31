"""
练习1：实现简单网格世界环境

这是强化学习最经典的入门环境。通过实现它，你会亲手体验到：
- 智能体、环境、状态、动作、奖励这些概念在代码里长什么样
- 环境的 step() 函数就是"给一个动作，返回下一个状态和奖励"
- 策略就是"根据状态决定动作"的函数

运行方式: python gridworld.py
"""

import random


class GridWorld:
    """
    5x5 网格世界

    坐标系:
    (0,0) (0,1) (0,2) (0,3) (0,4)
    (1,0) (1,1) (1,2) (1,3) (1,4)
    (2,0) (2,1) (2,2) (2,3) (2,4)
    (3,0) (3,1) (3,2) (3,3) (3,4)
    (4,0) (4,1) (4,2) (4,3) (4,4)

    S = 起点 (0,0)
    G = 终点 (4,4)
    T = 陷阱 (2,2)
    """

    ACTIONS = {
        0: (-1, 0),  # 上
        1: (1, 0),   # 下
        2: (0, -1),  # 左
        3: (0, 1),   # 右
    }
    ACTION_NAMES = {0: "上", 1: "下", 2: "左", 3: "右"}

    def __init__(self, size=5):
        self.size = size
        self.start = (0, 0)
        self.goal = (size - 1, size - 1)
        self.trap = (4, 2)
        self.state = self.start

    def reset(self):
        """重置环境到初始状态，返回初始状态"""
        self.state = self.start
        return self.state

    def step(self, action):
        """
        执行一个动作，返回 (下一个状态, 奖励, 是否结束)

        这个函数就是 RL 中"环境"的核心：
        - 输入：智能体选择的动作
        - 输出：新状态 + 即时奖励 + 是否结束
        """
        dr, dc = self.ACTIONS[action]
        new_row = max(0, min(self.size - 1, self.state[0] + dr))
        new_col = max(0, min(self.size - 1, self.state[1] + dc))
        self.state = (new_row, new_col)

        if self.state == self.goal:
            return self.state, 10.0, True     # 到达终点：大奖励，游戏结束
        elif self.state == self.trap:
            return self.state, -5.0, True     # 掉进陷阱：负奖励，游戏结束
        else:
            return self.state, -0.1, False    # 每走一步有微小惩罚，鼓励尽快到达终点

    def render(self):
        """打印当前网格世界的状态"""
        for r in range(self.size):
            row_str = ""
            for c in range(self.size):
                if (r, c) == self.state:
                    row_str += " A "   # 智能体
                elif (r, c) == self.goal:
                    row_str += " G "   # 终点
                elif (r, c) == self.trap:
                    row_str += " T "   # 陷阱
                elif (r, c) == self.start:
                    row_str += " S "   # 起点
                else:
                    row_str += " . "
            print(row_str)
        print()


def random_policy(state):
    """随机策略：不管状态是什么，随机选一个动作"""
    return random.randint(0, 3)

def random_avoid_trap_policy(state):
    """躲避策略v1：随机选动作，如果会进陷阱就重新选（递归）"""
    trap = (4,2)
    action = random.randint(0, 3)
    dr, dc = GridWorld.ACTIONS[action]
    new_row = max(0, min(4, state[0] + dr))
    new_col = max(0, min(4, state[1] + dc))
    new_state = (new_row, new_col)

    if new_state == trap:
        return random_avoid_trap_policy(state)
    else:
        return action


def random_avoid_trap_policy_v2(state):
    """躲避策略v2：先过滤掉会进陷阱的动作，再从安全动作中随机选"""
    trap = (4,2)
    row, col = state
    safe_actions = []
    for action, (dr, dc) in GridWorld.ACTIONS.items():
        new_row = max(0, min(4, row + dr))
        new_col = max(0, min(4, col + dc))
        if (new_row, new_col) != trap:
            safe_actions.append(action)
    return random.choice(safe_actions)

def greedy_policy(state):
    """
    贪心策略：总是朝终点方向走

    思考：这个策略会掉进陷阱吗？为什么？
    （提示：陷阱在 (2,2)，终点在 (4,4)）
    """
    row, col = state
    goal_row, goal_col = 4, 4

    if row < goal_row:
        return 1  # 下
    elif col < goal_col:
        return 3  # 右
    elif row > goal_row:
        return 0  # 上
    else:
        return 2  # 左


def run_episode(env, policy, verbose=True):
    """
    运行一个完整的 episode（从开始到结束）

    episode 就是 RL 中的"一局游戏"：从初始状态开始，
    智能体不断做决策，直到到达终点或掉进陷阱。
    """
    state = env.reset()
    total_reward = 0
    steps = 0

    if verbose:
        print(f"=== 开始新的 Episode ===")
        print(f"初始状态: {state}")
        env.render()

    while True:
        action = policy(state)
        next_state, reward, done = env.step(action)
        total_reward += reward
        steps += 1

        if verbose:
            print(f"步骤 {steps}: 状态 {state} → 动作 [{GridWorld.ACTION_NAMES[action]}] → "
                  f"新状态 {next_state}, 奖励 {reward:+.1f}")
            env.render()

        state = next_state

        if done:
            break

        if steps >= 100:
            if verbose:
                print("超过100步，强制结束")
            break

    if verbose:
        result = "到达终点!" if state == env.goal else "掉进陷阱!" if state == env.trap else "超时"
        print(f"=== Episode 结束 === {result}")
        print(f"总步数: {steps}, 总奖励: {total_reward:+.1f}")
        print()

    return total_reward, steps


if __name__ == "__main__":
    env = GridWorld()

    # --- 实验1：随机策略 ---
    print("=" * 50)
    print("实验1：随机策略（智能体随机乱走）")
    print("=" * 50)
    run_episode(env, random_policy)

    # --- 实验2：贪心策略 ---
    print("=" * 50)
    print("实验2：贪心策略（总是朝终点方向走）")
    print("=" * 50)
    run_episode(env, greedy_policy)

    # --- 实验3：统计对比 ---
    print("=" * 50)
    print("实验3：运行 1000 次，对比两种策略")
    print("=" * 50)

    random_rewards = []
    avoid_v1_rewards = []
    avoid_v2_rewards = []
    greedy_rewards = []

    for _ in range(1000):
        r, _ = run_episode(env, random_policy, verbose=False)
        random_rewards.append(r)
        r, _ = run_episode(env, random_avoid_trap_policy, verbose=False)
        avoid_v1_rewards.append(r)
        r, _ = run_episode(env, random_avoid_trap_policy_v2, verbose=False)
        avoid_v2_rewards.append(r)
        r, _ = run_episode(env, greedy_policy, verbose=False)
        greedy_rewards.append(r)

    print(f"随机策略     - 平均奖励: {sum(random_rewards)/len(random_rewards):+.2f}")
    print(f"躲避策略v1   - 平均奖励: {sum(avoid_v1_rewards)/len(avoid_v1_rewards):+.2f}")
    print(f"躲避策略v2   - 平均奖励: {sum(avoid_v2_rewards)/len(avoid_v2_rewards):+.2f}")
    print(f"贪心策略     - 平均奖励: {sum(greedy_rewards)/len(greedy_rewards):+.2f}")
    print()
    print("思考：")
    print("1. 贪心策略的平均奖励是多少？它会掉进陷阱吗？")
    print("2. 随机策略有时候也能到达终点，为什么平均奖励还是很低？")
    print("3. 有没有办法设计一个既不掉陷阱、又能最快到达终点的策略？")
