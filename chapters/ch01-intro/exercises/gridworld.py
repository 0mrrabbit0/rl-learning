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

class LearningAvoidPolicy:
    """
    经验学习策略：通过试错记住哪些状态是危险的

    核心思路：
    - 一开始什么都不知道，随机走
    - 掉进陷阱后，把陷阱位置记到 blacklist 里
    - 之后的 episode 中，随机走但避开 blacklist 中的状态
    - 不需要人告诉地图全貌，agent 自己从经验中学习
    """

    def __init__(self):
        self.blacklist = set()

    def policy(self, state):
        """根据当前 blacklist 选择安全的随机动作"""
        row, col = state
        safe_actions = []
        for action, (dr, dc) in GridWorld.ACTIONS.items():
            new_row = max(0, min(4, row + dr))
            new_col = max(0, min(4, col + dc))
            if (new_row, new_col) not in self.blacklist:
                safe_actions.append(action)
        if safe_actions:
            return random.choice(safe_actions)
        return random.randint(0, 3)

    def learn_from_episode(self, final_state, last_step_reward, done):
        """episode 结束后，如果因为大额负奖励而结束，就记住这个位置"""
        if done and last_step_reward <= -1.0:
            self.blacklist.add(final_state)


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

    # --- 实验4：经验学习策略 ---
    print()
    print("=" * 50)
    print("实验4：经验学习策略（从试错中学会避开陷阱）")
    print("=" * 50)

    learner = LearningAvoidPolicy()
    learning_rewards = []
    learning_outcomes = []  # 'goal', 'trap', 'timeout'

    for ep in range(1000):
        state = env.reset()
        total_reward = 0
        steps = 0
        last_reward = 0
        ep_done = False

        while True:
            action = learner.policy(state)
            next_state, reward, done = env.step(action)
            total_reward += reward
            last_reward = reward
            ep_done = done
            steps += 1
            state = next_state
            if done or steps >= 100:
                break

        learner.learn_from_episode(state, last_reward, ep_done)
        learning_rewards.append(total_reward)

        if state == env.goal:
            learning_outcomes.append('goal')
        elif state == env.trap:
            learning_outcomes.append('trap')
        else:
            learning_outcomes.append('timeout')

    first_100 = learning_rewards[:100]
    last_100 = learning_rewards[-100:]
    print(f"前 100 局平均奖励:  {sum(first_100)/len(first_100):+.2f}")
    print(f"后 100 局平均奖励:  {sum(last_100)/len(last_100):+.2f}")
    print(f"全部 1000 局平均:   {sum(learning_rewards)/len(learning_rewards):+.2f}")
    print(f"学到的危险状态:     {learner.blacklist}")

    first_trap = None
    for i, outcome in enumerate(learning_outcomes):
        if outcome == 'trap':
            first_trap = i + 1
            break

    if first_trap:
        print(f"第一次掉进陷阱:    第 {first_trap} 局")
        after_learn = learning_outcomes[first_trap:]
        trap_again = sum(1 for o in after_learn if o == 'trap')
        goal_count = sum(1 for o in after_learn if o == 'goal')
        timeout_count = sum(1 for o in after_learn if o == 'timeout')
        total_after = len(after_learn)
        print(f"学会后的表现({total_after}局): "
              f"到终点 {goal_count} | 掉陷阱 {trap_again} | 超时 {timeout_count}")
    else:
        print("运气太好，1000 局都没掉进陷阱！")

    print()
    print("思考：")
    print("1. 贪心策略的平均奖励是多少？它会掉进陷阱吗？")
    print("2. 随机策略有时候也能到达终点，为什么平均奖励还是很低？")
    print("3. 有没有办法设计一个既不掉陷阱、又能最快到达终点的策略？")
