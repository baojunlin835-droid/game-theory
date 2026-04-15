from ._builtin import Page, WaitPage


print("\n" + "=" * 70)
print("【DEBUG】开始定义页面类 (pages.py)")
print("=" * 70)


class Introduction(Page):
    print("\n【DEBUG】Introduction 页面类定义")
    print("-" * 70)
    print("说明: 这个页面显示游戏说明")
    print("操作: 玩家点击 Next 继续")
    pass


class Main(Page):
    print("\n【DEBUG】Main 页面类定义")
    print("-" * 70)

    form_model = 'player'
    print(f"  代码: form_model = '{form_model}'")
    print(f"  说明: 告诉 oTree 收集玩家数据")

    form_fields = ['decision']
    print(f"  代码: form_fields = {form_fields}")
    print(f"  说明: 指定收集 'decision' 字段")
    print(f"  效果: oTree 会自动生成表单，包含单选按钮")
    print(f"  HTML: <input type='radio' name='decision' value='Confess'>")
    print(f"        <input type='radio' name='decision' value='Remain silent'>")

    print("\n【DEBUG】Main 页面类定义完成")


class ResultsWaitPage(WaitPage):
    print("\n【DEBUG】ResultsWaitPage 页面类定义")
    print("-" * 70)
    print("说明: 这是一个等待页面")
    print("操作: 等待所有玩家都到达这个页面后，才继续执行")

    def after_all_players_arrive(self):
        print("\n" + "!" * 70)
        print("【DEBUG】after_all_players_arrive() 被调用")
        print("!" * 70)
        print("说明: 所有玩家都已做出决策，现在计算结果")

        group = self.group
        print(f"\n  当前小组: Group {group.id_in_subsession}")
        players = group.get_players()
        print(f"  小组玩家数: {len(players)}")

        for i, p in enumerate(players, 1):
            print(f"\n  玩家 {i}:")
            print(f"    - ID: {p.id_in_group}")
            print(f"    - 决策: {p.decision}")

        print(f"\n  开始计算结果...")
        for p in self.group.get_players():
            print(f"\n  → 调用 player {p.id_in_group}.set_payoff()")
            p.set_payoff()

        print(f"\n  ✓ 所有玩家的结果计算完成")
        print("!" * 70)


class Results(Page):
    print("\n【DEBUG】Results 页面类定义")
    print("-" * 70)
    print("说明: 显示最终结果")

    def vars_for_template(self):
        print(f"\n  【DEBUG】vars_for_template() 被调用 (player {self.player.id_in_group})")
        print("  说明: 准备传递给模板的数据")

        opponent = self.player.other_player()
        print(f"  1. 获取对手: player {opponent.id_in_group}")

        same_choice = self.player.decision == opponent.decision
        print(f"  2. 检查是否选择相同: {same_choice}")
        print(f"     - 我的决策: {self.player.decision}")
        print(f"     - 对手决策: {opponent.decision}")

        player_payoff = int(self.player.payoff)
        print(f"  3. 我的结果: {player_payoff} 年")

        opponent_payoff = int(opponent.payoff)
        print(f"  4. 对手的结果: {opponent_payoff} 年")

        data = {
            'opponent': opponent,
            'same_choice': same_choice,
            'player_payoff': player_payoff,
            'opponent_payoff': opponent_payoff
        }

        print(f"\n  ✓ 传递给模板的数据:")
        print(f"     - opponent: {opponent}")
        print(f"     - same_choice: {same_choice}")
        print(f"     - player_payoff: {player_payoff}")
        print(f"     - opponent_payoff: {opponent_payoff}")

        return data


print("\n" + "=" * 70)
print("【DEBUG】定义页面序列")
print("=" * 70)

page_sequence = [
    Introduction,
    Main,
    ResultsWaitPage,
    Results
]

print("页面执行顺序:")
for i, page in enumerate(page_sequence, 1):
    print(f"  {i}. {page.__name__}")

print("\n【DEBUG】pages.py 加载完成")
print("=" * 70)
