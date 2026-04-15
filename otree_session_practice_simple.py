"""
oTree Session 练习 - 简化版
使用 oTree 的命令行和网页界面来创建 session
"""

import subprocess
import webbrowser
import time
import os


# =====================================================
第1步：理解 oTree Session 配置
=====================================================

def show_session_configs():
    """
    显示 settings.py 中的所有 session 配��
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
    ]

    for i, config in enumerate(configs, 1):
        print(f"\n{i}. {config['display']}")
        print(f"   配置代码: {config['name']}")
        print(f"   需要玩家: {config['players']} 人")
        print(f"   说明: {config['description']}")

    print("\n" + "=" * 70)


# =====================================================
第2步：通过命令行创建 Session
=====================================================

def create_session_cli(config_name, num_participants=None):
    """
    使用命令行创建 session

    参数:
        config_name: 游戏配置名称
        num_participants: 参与者数量（可选）
    """
    print("\n" + "=" * 70)
    print(f"创建 Session: {config_name}")
    print("=" * 70)

    # 构建 otree 命令
    if num_participants:
        cmd = ['otree', 'createsession', config_name, '--num-participants', str(num_participants)]
    else:
        cmd = ['otree', 'createsession', config_name]

    print(f"\n执行命令: {' '.join(cmd)}")

    try:
        # 执行命令
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)

        # 显示输出
        print("\n✓ Session 创建成功!")
        print("\n输出信息:")
        print(result.stdout)

        return True

    except subprocess.CalledProcessError as e:
        print(f"\n❌ 创建失败!")
        print(f"错误信息: {e.stderr}")
        return False

    except FileNotFoundError:
        print("\n❌ 找不到 otree 命令!")
        print("请确保已安装 oTree: pip install otree")
        return False


# =====================================================
第3步：启动开发服务器
=====================================================

def start_devserver():
    """
    启动 oTree 开发服务器
    """
    print("\n" + "=" * 70)
    print("启动 oTree 开发服务器")
    print("=" * 70)

    print("\n正在启动服务器...")
    print("提示: 按 Ctrl+C 可以停止服务器\n")

    try:
        # 启动服务器
        subprocess.run(['otree', 'devserver'])

    except KeyboardInterrupt:
        print("\n\n服务器已停止")

    except FileNotFoundError:
        print("\n❌ 找不到 otree 命令!")
        print("请确保已安装 oTree: pip install otree")


# =====================================================
第4步：打开浏览器
=====================================================

def open_browser_urls(session_code=None):
    """
    在浏览器中打开 oTree 界面

    参数:
        session_code: session 代码（可选）
    """
    base_url = "http://127.0.0.1:8000"

    print("\n" + "=" * 70)
    print("打开浏览器")
    print("=" * 70)

    # 打开管理界面
    admin_url = f"{base_url}/admin"
    print(f"\n打开管理界面: {admin_url}")
    webbrowser.open(admin_url)

    # 如果提供了 session code，打开 session 页面
    if session_code:
        session_url = f"{base_url}/Session/{session_code}"
        print(f"打开 Session 页面: {session_url}")
        webbrowser.open(session_url)

    print("\n✓ 浏览器已打开")


# =====================================================
练习1：创建囚徒困境 Session
=====================================================

def exercise_1_prisoner_dilemma():
    """
    练习1：创建并运行囚徒困境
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
    print("步骤 1/4: 了解囚徒困境配置")
    print("=" * 70)
    print("\n游戏名称: Chapter 1: Prisoner's Dilemma")
    print("配置代码: prisoner")
    print("需要玩家: 2 人")
    print("\n游戏规则:")
    print("- 两个玩家被分开，无法沟通")
    print("- 每个玩家选择: 认罪 (Confess) 或 保持沉默 (Remain silent)")
    print("- 收益取决于两人的选择组合")

    input("\n按 Enter 键继续...")

    # 步骤2：检查服务器
    print("\n" + "=" * 70)
    print("步骤 2/4: 确认服务器运行")
    print("=" * 70)

    server_running = input("\noTree 开发服务器是否已在运行? (y/n): ").strip().lower()

    if server_running != 'y':
        print("\n请先启动服务器:")
        print("1. 打开一个新的终端窗口")
        print("2. 运行命令: cd \"当前目录\"")
        print("3. 运行命令: otree devserver")
        print("4. 服务器启动后，回到这里按 y")
        input("\n完成启动后按 Enter 键...")

    # 步骤3：打开浏览器
    print("\n" + "=" * 70)
    print("步骤 3/4: 打开管理界面")
    print("=" * 70)

    print("\n正在打开浏览器...")
    webbrowser.open("http://127.0.0.1:8000/admin")

    print("\n✓ 浏览器应该已经打开")
    print("\n接下来:")
    print("1. 在浏览器中点击 'Sessions' 标签")
    print("2. 点击 'Create session'")
    print("3. 选择 'Chapter 1: Prisoner's Dilemma'")
    print("4. 参与者数量输入: 2")
    print("5. 点击 'Create'")

    input("\n完成后按 Enter 键...")

    # 步骤4：获取参与链接
    print("\n" + "=" * 70)
    print("步骤 4/4: 参与游戏")
    print("=" * 70)

    print("\n在 Session 页面中:")
    print("1. 复制 'Participant URL'（玩家链接）")
    print("2. 打开 2 个新的浏览器窗口（或无痕模式）")
    print("3. 在每个窗口中分别粘贴链接")
    print("4. 模拟两个玩家进行游戏")

    print("\n提示:")
    print("- 玩家 1 先做决策")
    print("- 玩家 1 完成后会看到等待页面")
    print("- 玩家 2 做决策后，两人都会看到结果")

    print("\n" + "=" * 70)
    print("✓ 练习完成!")
    print("=" * 70)

    print("\n你可以:")
    print("- 尝试不同的决策组合")
    print("- 在管理界面查看结果")
    print("- 导出数据进行分析")


# =====================================================
练习2：通过命令行创建
=====================================================

def exercise_2_command_line():
    """
    练习2：使用命令行创建 session
    """
    print("\n" + "#" * 70)
    print("# 练习2: 命令行创建 Session")
    print("#" * 70)

    print("\n这个练习教你使用命令行工具")

    # 先显示可用配置
    show_session_configs()

    print("\n" + "=" * 70)
    print("命令示例:")
    print("=" * 70)

    print("\n# 创建囚徒困境 session (2个玩家)")
    print("otree createsession prisoner")

    print("\n# 创建选美比赛 session (3个玩家)")
    print("otree createsession beautyContest")

    print("\n# 指定参与者数量")
    print("otree createsession prisoner --num-participants 4")

    print("\n" + "=" * 70)

    choice = input("\n是否现在尝试创建? (y/n): ").strip().lower()

    if choice == 'y':
        config = input("\n请输入配置名称 (如 prisoner): ").strip()

        if config:
            num_input = input("参与者数量 (默认不填): ").strip()
            num = int(num_input) if num_input else None

            create_session_cli(config, num)


# =====================================================
主程序
=====================================================

if __name__ == "__main__":
    print("\n\n")
    print("#" * 70)
    print("# oTree Session 练习 - 简化版")
    print("#" * 70)

    print("\n" + "=" * 70)
    print("选择练习:")
    print("=" * 70)
    print("1. 查看所有可用的游戏配置")
    print("2. 练习1: 囚徒困境 (网页界面，推荐新手)")
    print("3. 练习2: 命令行创建")
    print("4. 帮助: 如何启动服务器")
    print("5. 退出")

    choice = input("\n请选择 (1-5): ").strip()

    if choice == "1":
        show_session_configs()

    elif choice == "2":
        exercise_1_prisoner_dilemma()

    elif choice == "3":
        exercise_2_command_line()

    elif choice == "4":
        print("\n" + "=" * 70)
        print("如何启动 oTree 开发服务器")
        print("=" * 70)

        print("\n步骤:")
        print("1. 打开终端/命令行")
        print("2. 进入项目目录:")
        print("   cd \"c:\\Users\\bao'jun'lin\\Desktop\\近期学习\\game-theory-and-behavior\"")
        print("3. 运行服务器:")
        print("   otree devserver")
        print("4. 等待看到:")
        print("   Starting development server at http://127.0.0.1:8000/")
        print("5. 保持终端窗口打开")

        print("\n提示:")
        print("- 服务器启动后不要关闭该窗口")
        print("- 可以在浏览器访问 http://127.0.0.1:8000")
        print("- 按 Ctrl+C 可以停止服务器")

    elif choice == "5":
        print("\n再见!")

    else:
        print("无效的选择")

    print("\n")
