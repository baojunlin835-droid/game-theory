from otree.api import Currency as c, currency_range
from ._builtin import Page, WaitPage
from .models import Constants


class Introduction(Page):
    def is_displayed(self):
        return self.round_number==1

class Main(Page):
    form_model = 'player'
    form_fields = ['produce']

class ResultsWaitPage(WaitPage):
    after_all_players_arrive = 'set_market'


class Chat(Page):
    timeout_seconds = 30

    def vars_for_template(self):
        return {
            'chat_channel': f'cournot_group_{self.group.id}',
            'chat_nickname': f'Player {self.player.id_in_group}'
        }

class Results(Page):
    def vars_for_template(self):
        return {
            'last_round': self.round_number == Constants.num_rounds
        }

page_sequence = [Introduction, Chat, Main, ResultsWaitPage, Results]
