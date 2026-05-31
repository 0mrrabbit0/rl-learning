"""
练习2：可视化智能体与环境的交互过程

这个练习帮你直观理解 RL 的核心循环：
    状态 → 策略选择动作 → 环境返回新状态和奖励 → 重复

运行方式: python visualize_interaction.py
"""

from gridworld import GridWorld, random_policy, greedy_policy, random_avoid_trap_policy, random_avoid_trap_policy_v2


def visualize_episode(env, policy, policy_name):
    """可视化一个 episode 的完整交互过程，记录每一步的状态转移"""

    state = env.reset()
    history = []
    total_reward = 0

    while True:
        action = policy(state)
        next_state, reward, done = env.step(action)
        total_reward += reward

        history.append({
            "step": len(history) + 1,
            "state": state,
            "action": GridWorld.ACTION_NAMES[action],
            "next_state": next_state,
            "reward": reward,
            "total_reward": total_reward,
        })

        state = next_state
        if done or len(history) >= 100:
            break

    # --- 打印交互过程表格 ---
    print(f"\n{'=' * 65}")
    print(f"  策略: {policy_name}")
    print(f"{'=' * 65}")
    print(f"{'步骤':>4} | {'状态':>7} | {'动作':>4} | {'新状态':>7} | {'即时奖励':>8} | {'累计奖励':>8}")
    print(f"{'-' * 65}")

    for h in history:
        print(f"{h['step']:>4} | {str(h['state']):>7} | {h['action']:>4} | "
              f"{str(h['next_state']):>7} | {h['reward']:>+8.1f} | {h['total_reward']:>+8.1f}")

    print(f"{'-' * 65}")

    if state == env.goal:
        result = "到达终点"
    elif state == env.trap:
        result = "掉进陷阱"
    else:
        result = "超时结束"

    print(f"  结果: {result} | 总步数: {len(history)} | 总奖励: {total_reward:+.1f}")
    print()

    # --- 打印路径图 ---
    print("  路径可视化:")
    path_positions = [h["state"] for h in history] + [history[-1]["next_state"]]
    path_order = {}
    for i, pos in enumerate(path_positions):
        if pos not in path_order:
            path_order[pos] = str(i)

    for r in range(env.size):
        row_str = "  "
        for c in range(env.size):
            pos = (r, c)
            if pos == env.goal and pos == state:
                row_str += " G* "
            elif pos == env.trap and pos == state:
                row_str += " T* "
            elif pos in path_order:
                row_str += f" {path_order[pos]:>2} "
            elif pos == env.goal:
                row_str += "  G "
            elif pos == env.trap:
                row_str += "  T "
            else:
                row_str += "  . "
        print(row_str)

    print(f"\n  数字 = 智能体第几步经过该格子, G = 终点, T = 陷阱")
    print()

    return history


def reward_analysis(env):
    """
    运行多次实验，分析奖励分布

    这个函数帮你理解"期望"的实际含义：
    跑很多次 → 算平均 → 这个平均值就接近"期望奖励"
    """
    print("=" * 65)
    print("  奖励分布分析（各跑 500 次）")
    print("=" * 65)

    for policy, name in [(random_policy, "随机策略"),
                         (random_avoid_trap_policy, "躲避策略v1"),
                         (random_avoid_trap_policy_v2, "躲避策略v2"),
                         (greedy_policy, "贪心策略")]:
        rewards = []
        outcomes = {"到达终点": 0, "掉进陷阱": 0, "超时": 0}

        for _ in range(500):
            state = env.reset()
            total_reward = 0
            steps = 0

            while True:
                action = policy(state)
                state, reward, done = env.step(action)
                total_reward += reward
                steps += 1
                if done or steps >= 100:
                    break

            rewards.append(total_reward)
            if state == env.goal:
                outcomes["到达终点"] += 1
            elif state == env.trap:
                outcomes["掉进陷阱"] += 1
            else:
                outcomes["超时"] += 1

        print(f"\n  [{name}]")
        print(f"  平均奖励（≈期望）: {sum(rewards) / len(rewards):+.2f}")
        print(f"  最高奖励: {max(rewards):+.1f}")
        print(f"  最低奖励: {min(rewards):+.1f}")
        print(f"  结果分布:")
        for outcome, count in outcomes.items():
            print(f"    {outcome}: {count}/500 ({count / 5:.1f}%)")

    print()


if __name__ == "__main__":
    env = GridWorld()

    print("这个练习展示 RL 的核心循环：状态 → 动作 → 奖励 → 新状态")
    print("观察两种策略的行为差异，思考：什么样的策略才是'好'策略？\n")

    # 可视化随机策略的一次运行
    visualize_episode(env, random_policy, "随机策略")

    # 可视化躲避策略v1的一次运行
    visualize_episode(env, random_avoid_trap_policy, "躲避策略v1（递归重试）")

    # 可视化躲避策略v2的一次运行
    visualize_episode(env, random_avoid_trap_policy_v2, "躲避策略v2（过滤选择）")

    # 可视化贪心策略的一次运行
    visualize_episode(env, greedy_policy, "贪心策略")

    # 统计分析
    reward_analysis(env)

    print("=" * 65)
    print("  思考题")
    print("=" * 65)
    print("""
  1. 贪心策略恰好避开了陷阱（先向下走到底再向右），但它并不"知道"
     陷阱的存在——只是碰巧路线没经过。如果陷阱在 (4,2) 呢？
     试试修改 gridworld.py 里 self.trap 的位置，看贪心策略还能不能赢。

  2. 随机策略 81% 的时间掉进陷阱，只有 16% 到达终点。
     能不能设计一个"知道陷阱在哪并绕开"的策略？
     试着在 gridworld.py 里写一个 smart_policy。

  3. 观察奖励分布分析：随机策略的"平均奖励"就是它的"期望奖励"。
     跑的次数越多，平均值越稳定——这就是数学基础里讲的大数定律。

  4. 核心问题：贪心策略和随机策略都是人写的固定规则。
     强化学习的目标是让智能体**自己学出**好策略——不需要人告诉它
     陷阱在哪，它通过反复试错（掉进陷阱拿负奖励）自己学会绕路。
     后面的章节我们就会实现这一点。
""")
