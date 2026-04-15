from otree.api import (
    models, widgets, BaseConstants, BaseSubsession, BaseGroup, BasePlayer
)


"""
Sim for "Prisoner's Dilemma" game. Each player is matched with another and do not know their
partner. Each must choose to confess or remain silent in the face of jail time. If both choose
to remain silent, then each serves one year. If both choose to confess then each serve 5 years.
If one player chooses to remain silent and the other chooses to confess, then the former serves
10 years while the latter serves 0. Players will learn of their partner's choices and their
outcome at the end.

*** DEBUG VERSION - 每一行代码都会输出调试信息 ***
"""


class Constants(BaseConstants):
    print("=" * 70)
    print("【DEBUG】Constants 类开始定义")
    print("-" * 70)

    name_in_url = 'prisoner'
    print(f"  ✓ name_in_url = '{name_in_url}'")

    players_per_group = 2
    print(f"  ✓ players_per_group = {players_per_group}")

    num_rounds = 1
    print(f"  ✓ num_rounds = {num_rounds}")

    instructions_template = 'prisoner/instructions.html'
    print(f"  ✓ instructions_template = '{instructions_template}'")

    print("【DEBUG】Constants 类定义完成\n")


class Subsession(BaseSubsession):
    print("【DEBUG】Subsession 类定义")
    pass


class Group(BaseGroup):
    print("【DEBUG】Group 类定��")
    pass


class Player(BasePlayer):
    print("【DEBUG】Player 类开始定义")
    print("-" * 70)

    print("  【DEBUG】创建 decision 字段")
    decision = models.StringField(
        choices=['Confess', 'Remain silent'],
        widget=widgets.RadioSelect,
        label='Please choose to confess or remain silent.'
    )
    print("  ✓ decision 字段创建成功")
    print("    - choices: ['Confess', 'Remain silent']")
    print("    - widget: RadioSelect (单选按钮)")
    print("    - label: 'Please choose to confess or remain silent.'")

    print("\n  【DEBUG】创建 partner_decision 字段")
    partner_decision = models.StringField()
    print("  ✓ partner_decision 字段创建成功")

    def other_player(self):
        print(f"    【DEBUG】other_player() 被调用 (player {self.id_in_group})")
        other = self.get_others_in_group()[0]
        print(f"    ✓ 返回对手: player {other.id_in_group}")
        return other

    def set_payoff(self):
        print(f"\n    【DEBUG】set_payoff() 被调用 (player {self.id_in_group})")
        print("    " + "-" * 60)

        print(f"    1. 我的决策: {self.decision}")
        opponent = self.other_player()
        print(f"    2. 对手的决策: {opponent.decision}")

        payoff = {
            'Confess':
                {
                    'Confess': 5,
                    'Remain silent': 0
                },
            'Remain silent':
                {
                    'Confess': 10,
                    'Remain silent': 1
                }
        }

        print("\n    3. 支付矩阵:")
        print("       payoff = {")
        print("           'Confess': {'Confess': 5, 'Remain silent': 0},")
        print("           'Remain silent': {'Confess': 10, 'Remain silent': 1}")
        print("       }")

        print(f"\n    4. 查找 payoff[{self.decision}][{opponent.decision}]")

        my_payoff = payoff[self.decision][opponent.decision]
        print(f"    5. 结果: payoff = {my_payoff}")

        self.payoff = my_payoff
        print(f"    6. 保存: self.payoff = {self.payoff}")

        self.partner_decision = opponent.decision
        print(f"    7. 保存: self.partner_decision = {self.partner_decision}")

        print(f"    ✓ set_payoff() 完成 (player {self.id_in_group} 获得 {self.payoff} 年)")
