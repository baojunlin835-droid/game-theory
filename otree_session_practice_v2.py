"""
oTree Session 练习 - 简化版（支持新版 oTree）
使用 oTree 的网页界面来创建 session（最可靠的方法）
"""

import webbrowser
import time


# =====================================================
第1步：理解 oTree Session 配置
=====================================================

def show_session_configs():
    """
    显示 settings.py 中的所有 session 配置
    """
    print("=" * 70)
    print("当前项目中的所有游戏配置")
    print("=" * 70)

    configs = [
        {
            'name': 'prisoner',
            'display': 'Chapter 1: Prisoner\'s Dilemma (囚徒困境)',
            'players': 2,
            'description': '两个玩家，选择认罪或保持沉默'
        },
        {
            'name': 'beautyContest',
            'display': 'Chapter 1: The Beauty Contest (选美比赛)',
            'players': 3,
            'description': '猜接近平均值2/3的数字'
        },
        {
            'name': 'secondPrice',
            'display': 'Chapter 3: Second Price Auction (第二价格拍卖)',
            'players': 4,
            'description': '4人拍卖，第二高价成交'
        },
        {
            'name': 'ultimatum',
            'display': 'Ultimatum Game (最后通牒博弈)',
            'players': 2,
            'description': '分配金钱，接受者可以拒绝'
        },
        {
            'name': 'trust',
            'display': 'Trust Game (信任博弈)',
            'players': 2,
            'description': '投资和回报游戏'
        },
        {
            'name': 'cournot',
            'display': 'Cournot Game (古诺竞争)',
            'players': 2,
            'description': '双寡头产量竞争'
        },
        {
            'name': 'battle',
            'display': 'Battle of the Sexes (性别之战)',
            'players': 2,
            'description': '协调博弈'
        },
        {
            'name': 'public_goods',
            'display': 'Public Goods (公共品博弈)',
            'players': 3,
            'description': '公共物品贡献'
        },
    ]

    for i, config in enumerate(configs, 1):
        print(f"\n{i}. {config['display']}")
        print(f"   配置代码: {config['name']}")
        print(f"   需要玩家: {config['players']} 人")
        print(f"   说明: {config['description']}")

    print("\n" + "=" * 70)


# =====================================================
练习1：创建囚徒困境 Session（推荐新手）
=====================================================

def exercise_1_prisoner_dilemma():
    """
    练习1：创建并运行囚徒困境（通过网页界面）
    """
    print("\n" + "#" * 70)
    print("# 练习1: 囚徒困境 Session 创建")
    print("#" * 70)

    print("\n这个练习将教你:")
    print("1. 启动 oTree 开发服务器")
    print("2. 通过网页界面创建 session")
    print("3. 作为玩家参与游戏")
    print("4. 查看结果")

    input("\n按 Enter 键继续...")

    # 步骤1：显示配置信息
    print("\n" + "=" * 70)
    print("步骤 1/5: 了解囚徒困境配置")
    print("=" * 70)
    print("\n游戏名称: Chapter 1: Prisoner's Dilemma")
    print("配置代码: prisoner")
    print("需要玩家: 2 人")
    print("\n游戏规则:")
    print("- 两个玩家被分开，无法沟通")
    print("- 每个玩家选择: 认罪 (Confess) 或 保持沉默 (Remain silent)")
    print("- 收益取决于两人的选择组合")
    print("\n支付矩阵:")
    print("┌─────────────┬──────────┬──────────┐")
    print("│             │ 玩家2认罪 │玩家2沉默  │")
    print("├─────────────┼──────────┼──────────┤")
    print("│ 玩家1认罪   │   5, 5   │   0, 10  │")
    print("│ 玩家1沉默   │  10, 0   │   1, 1   │")
    print("└─────────────┴──────────┴──────────┘")
    print("(数字表示坐牢年数，越小越好)")

    input("\n按 Enter 键继续...")

    # 步骤2：检查服务器
    print("\n" + "=" * 70)
    print("步骤 2/5: 确认服务器运行")
    print("=" * 70)

    print("\n⚠️  重要: 请先启动 oTree 开发服务器!")
    print("\n在另一个终端窗口中运行:")
    print("  cd \"c:\\Users\\bao'jun'lin\\Desktop\\近期学习\\game-theory-and-behavior\"")
    print("  otree devserver")

    server_running = input("\n服务器是否已在运行? (y/n): ").strip().lower()

    if server_running != 'y':
        print("\n请先启动服务器，然后重新运行此脚本")
        return

    # 步骤3：打开浏览器
    print("\n" + "=" * 70)
    print("步骤 3/5: 打开管理界面")
    print("=" * 70)

    print("\n正在打开管理界面...")
    webbrowser.open("http://127.0.0.1:8000")

    print("\n✓ 浏览器应该已经打开")
    print("\n如果浏览器没有自动打开，请手动访问:")
    print("  http://127.0.0.1:8000")

    input("\n按 Enter 键继续...")

    # 步骤4：详细指导
    print("\n" + "=" * 70)
    print("步骤 4/5: 创建 Session")
    print("=" * 70)

    print("\n在浏览器中按照以下步骤操作:")
    print("\n1. 点击 'Sessions' 标签")
    print("2. 点击 'Create session' 或 'New session'")
    print("3. 在下拉菜单中选择:")
    print("   'Chapter 1: Prisoner's Dilemma'")
    print("4. 参与者数量输入: 2")
    print("5. 点击 'Create' 或 'Next'")

    input("\n完成后按 Enter 键...")

    # 步骤5：获取参与链接
    print("\n" + "=" * 70)
    print("步骤 5/5: 参与游戏")
    print("=" * 70)

    print("\n在 Session 页面中:")
    print("\n1. 向下滚动找到 'Participant URLs' 或 '参与链接'")
    print("2. 复制第一个玩家的链接")
    print("3. 打开一个新的浏览器窗口（或无痕模式）")
    print("4. 粘贴链接并回车")
    print("5. 重复步骤 2-4 为第二个玩家")

    print("\n游戏流程:")
    print("\n玩家 1:")
    print("  - 阅读游戏说明")
    print("  - 选择决策: Confess (认罪) 或 Remain silent (保持沉默)")
    print("  - 点击 Submit (提交)")
    print("  - 等待玩家 2 完成")

    print("\n玩家 2:")
    print("  - 阅读游戏说明")
    print("  - 选择决策")
    print("  - 点击 Submit")
    print("  - 两个玩家都会看到结果!")

    print("\n" + "=" * 70)
    print("✓ 练习完成!")
    print("=" * 70)

    print("\n实验建议:")
    print("- 尝试不同的决策组合")
    print("- 在管理界面 (Admin) 查看结果")
    print("- 点击 'Results' 查看详细数据")
    print("- 点击 'Export' 导出数据到 CSV")


# =====================================================
练习2：创建选美比赛
=====================================================

def exercise_2_beauty_contest():
    """
    练习2：创建选美比赛
    """
    print("\n" + "#" * 70)
    print("# 练习2: 选美比赛 (Beauty Contest)")
    print("#" * 70)

    print("\n游戏规则:")
    print("- 需要 3 个玩家")
    print("- 每个玩家选择一个 0-100 之间的数字")
    print("- 目标是猜中接近所有人平均值 2/3 的数字")
    print("- 最接近的人获胜")

    print("\n配置代码: beautyContest")
    print("需要玩家: 3 人")

    input("\n按 Enter 键继续...")

    print("\n" + "=" * 70)
    print("创建步骤:")
    print("=" * 70)

    print("\n1. 确保服务器正在运行 (otree devserver)")
    print("2. 访问: http://127.0.0.1:8000")
    print("3. 点击 'Sessions' -> 'Create session'")
    print("4. 选择 'Chapter 1: The Beauty Contest'")
    print("5. 参与者数量: 3")
    print("6. 点击 'Create'")
    print("7. 复制 3 个玩家的链接到不同窗口")
    print("8. 每个玩家输入一个数字")
    print("9. 查看结果!")

    print("\n提示:")
    print("- 如果大家都理性选择，最终会收敛到 0")
    print("- 但实际实验中，人们通常会选择 20-40 之间的数字")


# =====================================================
练习3：创建其他游戏
=====================================================

def exercise_3_other_games():
    """
    练习3：创建其他游戏
    """
    print("\n" + "#" * 70)
    print("# 练习3: 创建其他游戏")
    print("#" * 70)

    show_session_configs()

    print("\n" + "=" * 70)
    print("推荐尝试的游戏:")
    print("=" * 70)

    print("\n1. ultimatum (最后通牒博弈)")
    print("   - 玩家1提议如何分配金钱")
    print("   - 玩家2可以接受或拒绝")
    print("   - 如果拒绝，双方都得 0")

    print("\n2. trust (信任博弈)")
    print("   - 玩家1决定投资多少")
    print("   - 投资金额会翻倍")
    print("   - 玩家2决定返还多少")

    print("\n3. cournot (古诺竞争)")
    print("   - 两家公司选择产量")
    print("   - 产量越高，价格越低")
    print("   - 目标是最大化利润")

    print("\n" + "=" * 70)
    print("创建方法:")
    print("=" * 70)

    print("\n1. 访问: http://127.0.0.1:8000")
    print("2. Sessions -> Create session")
    print("3. 选择你想要的游戏")
    print("4. 输入参与者数量")
    print("5. 创建并开始!")


# =====================================================
帮助：如何启动服务器
=====================================================

def show_server_help():
    """
    显示如何启动服务器的帮助
    """
    print("\n" + "=" * 70)
    print("如何启动 oTree 开发服务器")
    print("=" * 70)

    print("\n步骤:")
    print("1. 打开终端/PowerShell/CMD")
    print("2. 进入项目目录:")
    print("   cd \"c:\\Users\\bao'jun'lin\\Desktop\\近期学习\\game-theory-and-behavior\"")
    print("\n3. 运行服务器:")
    print("   otree devserver")
    print("\n4. 等待看到:")
    print("   Starting development server at http://127.0.0.1:8000/")
    print("   或")
    print("   Django version ..., starting server at http://127.0.0.1:8000/")
    print("\n5. 保持终端窗口打开")

    print("\n" + "=" * 70)
    print("常见问题:")
    print("=" * 70)

    print("\nQ: 提示 'command not found' 或 '不是内部命令'?")
    print("A: 需要先安装 oTree:")
    print("   pip install otree")

    print("\nQ: 提示端口被占用?")
    print("A: 使用其他端口:")
    print("   otree devserver 8001")

    print("\nQ: 如何停止服务器?")
    print("A: 在终端窗口按 Ctrl+C")

    print("\nQ: 服务器启动后如何访问?")
    print("A: 在浏览器打开:")
    print("   http://127.0.0.1:8000")


# =====================================================
主程序
=====================================================

if __name__ == "__main__":
    print("\n\n")
    print("#" * 70)
    print("# oTree Session 练习 - 使用网页界面")
    print("#" * 70)

    print("\n" + "=" * 70)
    print("选择练习:")
    print("=" * 70)
    print("1. 查看所有可用的游戏配置")
    print("2. 练习1: 囚徒困境 (推荐新手)")
    print("3. 练习2: 选美比赛")
    print("4. 练习3: 创建其他游戏")
    print("5. 帮助: 如何启动服务器")
    print("6. 退出")

    choice = input("\n请选择 (1-6): ").strip()

    if choice == "1":
        show_session_configs()

    elif choice == "2":
        exercise_1_prisoner_dilemma()

    elif choice == "3":
        exercise_2_beauty_contest()

    elif choice == "4":
        exercise_3_other_games()

    elif choice == "5":
        show_server_help()

    elif choice == "6":
        print("\n再见! 祝你学习愉快!")

    else:
        print("无效的选择")

    print("\n")
