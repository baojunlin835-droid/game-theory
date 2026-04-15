"""
独立运行囚徒困境逻辑 - 不需要 oTree 服务器
这个脚本模拟囚徒困境的核心逻辑
"""

class Player:
    """模拟 oTree 的 Player 类"""
    def __init__(self, id_in_group):
        self.id_in_group = id_in_group
        self.decision = None
        self.payoff = 0
        self.partner_decision = None

    def __repr__(self):
        return f"Player({self.id_in_group})"


class Group:
    """模拟 oTree 的 Group 类"""
    def __init__(self, players):
        self.players = players

    def get_players(self):
        return self.players

    def get_player(self, id_in_group):
        for p in self.players:
            if p.id_in_group == id_in_group:
                return p
        return None


def other_player(player, group):
    """获取对手"""
    for p in group.get_players():
        if p.id_in_group != player.id_in_group:
            return p
    return None


def set_payoff(player, group):
    """计算玩家的结果"""
    opponent = other_player(player, group)

    # 支付矩阵
    payoff = {
        'Confess': {
            'Confess': 5,
            'Remain silent': 0
        },
        'Remain silent': {
            'Confess': 10,
            'Remain silent': 1
        }
    }

    # 计算结果
    player.payoff = payoff[player.decision][opponent.decision]
    player.partner_decision = opponent.decision


def play_prisoners_dilemma(player1_choice, player2_choice):
    """
    运行囚徒困境游戏

    参数:
      player1_choice: 'Confess' 或 'Remain silent'
        player2_choice: 'Confess' 或 'Remain silent'

    返回:
        两个玩家的结果
    """
    print("=" * 70)
    print("囚徒困境游戏开始")
    print("=" * 70)

    # 创建玩家
    player1 = Player(1)
    player2 = Player(2)
    print(f"\n✓ 创建了 {player1} 和 {player2}")

    # 设置决策
    player1.decision = player1_choice
    player2.decision = player2_choice
    print(f"✓ 玩家 1 选择: {player1.decision}")
    print(f"✓ 玩家 2 选择: {player2.decision}")

    # 创建小组
    group = Group([player1, player2])

    # 计算结果
    print("\n开始计算结果...")
    set_payoff(player1, group)
    set_payoff(player2, group)

    # 显示结果
    print("\n" + "=" * 70)
    print("游戏结果")
    print("=" * 70)
    print(f"\n玩家 1:")
    print(f"  - 决策: {player1.decision}")
    print(f"  - 对手决策: {player1.partner_decision}")
    print(f"  - 结果: 坐牢 {player1.payoff} 年")

    print(f"\n玩家 2:")
    print(f"  - 决策: {player2.decision}")
    print(f"  - 对手决策: {player2.partner_decision}")
    print(f"  - 结果: 坐牢 {player2.payoff} 年")

    # 判断结果
    print("\n" + "-" * 70)
    if player1.decision == player2.decision:
        print(f"两个玩家都选择了 {player1.decision.lower()}")
    else:
        print(f"玩家 1 选择了 {player1.decision.lower()}")
        print(f"玩家 2 选择了 {player2.decision.lower()}")

    print("\n" + "=" * 70)

    return player1, player2


# 测试不同的场景
if __name__ == "__main__":
    print("\n\n")
    print("#" * 70)
    print("# 囚徒困境 - 独立运行版本")
    print("#" * 70)

    # 场景 1: 都保持沉默
    print("\n\n【场景 1】两个玩家都保持沉默")
    play_prisoners_dilemma('Remain silent', 'Remain silent')

    # 场景 2: 都认罪
    print("\n\n【场景 2】两个玩家都认罪")
    play_prisoners_dilemma('Confess', 'Confess')

    # 场景 3: 玩家 1 认罪，玩家 2 沉默
    print("\n\n【场景 3】玩家 1 认罪，玩家 2 沉默")
    play_prisoners_dilemma('Confess', 'Remain silent')

    # 场景 4: 玩家 1 沉默，玩家 2 认罪
    print("\n\n【场景 4】玩家 1 沉默，玩家 2 认罪")
    play_prisoners_dilemma('Remain silent', 'Confess')

    print("\n\n")
    print("#" * 70)
    print("# 所有场景演示完成")
    print("#" * 70)
    print("\n")
