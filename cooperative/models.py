from otree.api import (
    models, widgets, BaseConstants, BaseSubsession, BaseGroup, BasePlayer,
    Currency as c, currency_range
)

import random as R

author = 'Corey Scheinfeld'

doc = """
Your app description
"""


class Constants(BaseConstants):
    name_in_url = 'cooperative'
    players_per_group = 2
    num_rounds = 2

    instructions_template = 'cooperative/instructions.html'
    instructions_template2 = 'cooperative/part2.html'

    A_role = 'A'
    B_role = 'B'
    C_role = 'C'

class Subsession(BaseSubsession):
    def creating_session(self):
        self.group_randomly()
        groups = self.get_groups()
        for g in groups:
            players = g.get_players()
            for p in players:
                if p.id_in_group == 1:
                    p.lottery_value = 1.25
                if p.id_in_group ==2:
                    p.lottery_value = 3.75


class Group(BaseGroup):
    def live_auction(self, player, data):
        # Simple version - just echo back
        print('Method called')
        print('Data:', data)

        try:
            if data == 'game_finished':
                return {1: 'game_finished', 2: 'game_finished'}

            if isinstance(data, list) and len(data) == 2:
                keep_val = int(data[0])
                give_val = int(data[1])

                # 验证数据有效性
                if keep_val < 0 or give_val < 0:
                    return {player.id_in_group: {'type': 'error', 'message': '门票数量不能为负数'}}
                if keep_val + give_val > 100:
                    return {player.id_in_group: {'type': 'error', 'message': '门票总数不能超过100'}}

                # Send to other player
                if player.id_in_group == 1:
                    player.keep = keep_val
                    player.give = give_val
                    return {2: {'type': 'proposal', 'sender': 1, 'keep': keep_val, 'give': give_val}}
                else:
                    player.keep = keep_val
                    player.give = give_val
                    return {1: {'type': 'proposal', 'sender': 2, 'keep': keep_val, 'give': give_val}}

            return {player.id_in_group: {'type': 'error', 'message': 'Invalid data'}}
        except Exception as e:
            print(f'Error in live_auction: {e}')
            return {player.id_in_group: {'type': 'error', 'message': f'服务器错误: {str(e)}'}}

    def set_payoffs(self):
        players = self.get_players()
        for p in players:
            p.chance = R.randint(1, 100)
            if p.chance <= p.keep:
                p.payoff = p.lottery_value
            else:
                p.payoff = 0


class Player(BasePlayer):

    def live_auction(self, data):
        return self.group.live_auction(self, data)


    my_page_timeout_seconds = models.IntegerField(initial = 300)
    offer_accepted = models.BooleanField()
    lottery_value = models.FloatField()
    chance = models.IntegerField()
    give = models.IntegerField(initial= 0)
    keep = models.IntegerField(initial = 0)
