# -*- coding: utf-8 -*-
from os import environ

# if you set a property in SESSION_CONFIG_DEFAULTS, it will be inherited by all configs
# in SESSION_CONFIGS, except those that explicitly override it.
# the session config can be accessed from methods in your apps as self.session.config,
# e.g. self.session.config['participation_fee']

SESSION_CONFIG_DEFAULTS = {
    'real_world_currency_per_point': 1.00,
    'participation_fee': 0.00,
    
}
SESSION_CONFIGS = [
    {
        'name': 'beautyContest',
        'display_name': '第1章：选美竞赛',
        'num_demo_participants': 3,
        'app_sequence': ['beautyContest'],
        'endowment': 100,
        'doc': """Edit the value of the 'endowment' variable to change the maximum guess that players may make."""
    },
    {
        'name': 'prisoner',
        'display_name': "第1章：囚徒困境",
        'num_demo_participants': 2,
        'app_sequence': ['prisoner']
    },
    {
        'name': 'secondPrice',
        'display_name': '第3章：二级价格拍卖',
        'num_demo_participants': 4,
        'app_sequence': ['secondPrice'],
        'players_per_group': 4,
        'doc': """The 'players_per_group' variable is configurable and has a default value of 4."""
    },
    {
        'name': 'priceComp',
        'display_name': '第3章：价格竞争',
        'num_demo_participants': 2,
        'app_sequence': ['priceComp']
    },
    {
        'name': 'frontrunner',
        'display_name': '第4章：领跑者-挑战者博弈',
        'num_demo_participants': 2,
        'app_sequence': ['frontrunner']
    },
    {
        'name': 'oneill',
        'display_name': "第5章：奥尼尔博弈",
        'num_demo_participants': 2,
        'app_sequence': ['oneill']
    },
    {
            'name': 'cournot',
            'display_name': '第6章：古诺双寡头博弈',
            'num_demo_participants': 2,
            'app_sequence': ['cournot']
    },
    {
        'name': 'traveler',
        'display_name': "第6章：旅行者困境",
        'num_demo_participants': 2,
        'app_sequence': ['traveler']
    },
    {
        'name': 'minimum',
        'display_name': '第7章：最小努力博弈',
        'num_demo_participants': 5,
        'app_sequence': ['minimum'],
        'players_per_group': 5,
        'doc': """The 'players_per_group' variable is configurable and has a default value of 5."""
    },
    {
        'name': 'minimum_message',
        'display_name': '第7章：最小努力博弈（带消息）',
        'num_demo_participants': 5,
        'app_sequence': ['minimum_message'],
        'players_per_group': 5,
        'doc': """最小努力博弈的变体，每轮随机选择一个玩家发送��息给全组，所有人看到消息后同时做决策。"""
    },
    {
        'name': 'minimum_leader',
        'display_name': '第7章：最小努力博弈（带领导者）',
        'num_demo_participants': 5,
        'app_sequence': ['minimum_leader'],
        'players_per_group': 5,
        'doc': """最小努力博弈的变体，每轮随机选择一个玩家作为领导者先决策，其他玩家可以看到领导者的选择后再做决策。"""
    },
    {
        'name': 'staghunt_chat',
        'display_name': '第7章：猎鹿博弈（带聊天）',
        'num_demo_participants': 2,
        'app_sequence': ['staghunt_chat'],
        'players_per_group': 2,
        'doc': """猎鹿博弈的变体，每轮决策前有3分钟组内聊天时间，最后1分钟倒计时提醒。"""
    },
    {
        'name': 'minimum_backup',
        'display_name': '第7章：最小努力博弈（带聊天）',
        'num_demo_participants': 5,
        'app_sequence': ['minimum_backup'],
        'players_per_group': 5,
        'doc': """带组内聊天功能的最小努力博弈，决策前有1分钟讨论时间。"""
    },
    {
        'name': 'battle',
        'display_name': '第7章：性别战',
        'num_demo_participants': 2,
        'app_sequence': ['battle']
    },
    {
        'name': 'staghunt',
        'display_name': '第7章：猎鹿博弈',
        'num_demo_participants': 2,
        'app_sequence': ['staghunt']
    },
    {
        'name': 'nct',
        'display_name': '第8章：不可置信威胁博弈',
        'num_demo_participants': 2,
        'app_sequence': ['nct']
    },
    {
        'name': 'voluntary',
        'display_name': '第9章：自愿贡献博弈',
        'num_demo_participants': 4,
        'app_sequence': ['voluntary'],
        'players_per_group': 4,
        'endowment': 20,
        'doc': """The 'players_per_group' variable is configurable and has a default value of 5."""
    },
    {
        'name': 'repeated_flip',
        'display_name': '第10章：随机长度重复博弈',
        'num_demo_participants': 4,
        'app_sequence': ['repeated_flip']
    },
    {
        'name': 'acquiring',
        'display_name': '第11章：收购公司',
        'num_demo_participants': 2,
        'app_sequence': ['acquiring']
    },
    {
        'name': 'jobMarket',
        'display_name': '第12章：劳动力市场信号博弈',
        'num_demo_participants': 2,
        'app_sequence': ['jobMarket']
    },
    {
        'name': 'firstPrice',
        'display_name': '第13章：一级价格私有价值拍卖',
        'num_demo_participants': 2,
        'app_sequence': ['firstPrice'],
        'players_per_group': 2,
        'doc': """The 'players_per_group' variable is configurable and has a default value of 4."""
    },
    {
        'name': 'firstPrice_common',
        'display_name': '第13章：一级价格共同价值拍卖',
        'num_demo_participants': 2,
        'app_sequence': ['firstPrice_common'],
        'players_per_group': 2,
        'doc': """The 'players_per_group' variable is configurable and has a default value of 4."""
    },
    {
        'name': 'ultimatum',
        'display_name': '第14章：最后通牒讨价还价',
        'num_demo_participants': 2,
        'app_sequence': ['ultimatum']
    },
    {
        'name': 'cooperative',
        'display_name': '第15章：纳什讨价还价',
        'num_demo_participants': 2,
        'app_sequence': ['cooperative']
    },
    {
        'name': 'coalition_formation',
       'display_name': '第16章：联盟形成博弈',
       'num_demo_participants': 3,
        'app_sequence': ['coalition_formation']
    },
    {
        'name': 'matching',
        'display_name': '第17章：匹配市场博弈',
        'num_demo_participants': 5,
        'app_sequence': ['matching'],
        'players_per_group': 5,
        'doc': """The 'players_per_group' variable is configurable and has a default value of 5."""
    },
    {
        'name': 'trust',
        'display_name': '第18章：信任博弈',
        'num_demo_participants': 2,
        'app_sequence': ['trust'],
        'endowment': 10,
        'multiplier': 3,
        'doc': """The 'endowment' variable determines how much Player A is initially given. The 'multiplier' variable
        determines how much the amount sent by Player A is multiplied by. Default values are 10 and 3, respectively."""
    },

    {
        'name': 'punishment',
        'display_name': '第19章：带惩罚的自愿贡献博弈',
        'num_demo_participants': 4,
        'app_sequence': ['punishment'],
        'players_per_group': 4,
        'endowment': 20,
        'doc': """The 'players_per_group' variable is configurable and has a default value of 4. The 'endowment' variable
        determines how much money is given to each player in the first stage of the game."""
    },
    {
        'name': 'pool',
        'display_name': '第20章：公共池资源博弈',
        'num_demo_participants': 8,
        'app_sequence': ['pool'],
        'endowment': 20
    },
    {
        'name': 'voter',
        'display_name': '第21章：中位选民博弈',
        'num_demo_participants': 2,
        'app_sequence': ['voter']
    },
    {
        'name': 'participation',
        'display_name': '第22章：参与博弈',
        'num_demo_participants': 4,
        'app_sequence': ['participation']
    },
    {
        'name': 'condorcet',
        'display_name': '第23章：孔多塞陪审团博弈',
        'num_demo_participants': 3,
        'app_sequence': ['condorcet']
    },
    {
        'name': 'normalForm',
        'display_name': '第24章：带信念的范式博弈',
        'num_demo_participants': 2,
        'app_sequence': ['normalForm'],
        'number_of_rounds': 10,
        'display_all_history': True,
        'doc': """The 'number_of_rounds' variable is configurable and has a default value of 10. The 'display_all_history'
        variable determines whether players see values from only the previous round of play or all rounds of play. Its
        default value is false, so players can review choices from only one round."""
    },
    {
        'name': 'hawk_dove',
        'display_name': '第25章：鹰鸽博弈',
        'num_demo_participants': 2,
        'app_sequence': ['hawk_dove']
    },
    {
        'name': 'pennies',
        'display_name': '第26章：非对称匹配便士',
        'num_demo_participants': 2,
        'app_sequence': ['pennies']
    },

    {
        'name': 'eleven',
        'display_name': '第27章：11-20索要博弈',
        'num_demo_participants': 2,
        'app_sequence': ['eleven']
    },
    {
        'name': 'holdup',
        'display_name': '第28章：报复性要挟',
        'num_demo_participants': 2,
        'app_sequence': ['holdup']
    },
 


]


LANGUAGE_CODE = 'zh-hans'

REAL_WORLD_CURRENCY_CODE = 'USD'
REAL_WORLD_CURRENCY_DECIMAL_PLACES = 2
USE_POINTS = False

ROOMS = [
    {
        'name': 'class',
        'display_name': '博弈论课程',
        'participant_label_file':'_rooms/gametheory_class.txt'
    },
]

ADMIN_USERNAME = 'admin'
# for security, best to set admin password in an environment variable
ADMIN_PASSWORD = 'SET_PASSWORD_HERE'

DEMO_PAGE_INTRO_HTML = '测试和演示链接。<br/> 要启动正式研究，请通过设置房间来创建持久链接，或者通过会话页面创建会话。'

SECRET_KEY = 'asdfk3i3vnaasp9393nansadf;lk1'

OTREE_AUTH_LEVEL = 'STUDY'

ACCESS_CODE_FOR_DEFAULT_SESSION = 'Kemba'

# if an app is included in SESSION_CONFIGS, you don't need to list it here
INSTALLED_APPS = ['otree']
