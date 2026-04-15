# oTree Session 创建练习指南

这个文档教你如何使用 `otree_session_practice.py` 来练习创建和管理 oTree session。

## 📋 文件结构

`otree_session_practice.py` 包含以下几个部分：

### 第1部分：理解 Session 配置
- `list_available_sessions()` - 列出所有可用的游戏

### 第2部分：创建 Session
- `create_prisoner_dilemma_session()` - 创建囚徒困境
- `create_custom_session()` - 创建任意游戏

### 第3部分：获取链接
- `get_session_links()` - 获取所有链接
- `open_participant_links()` - 自动打开浏览器

### 第4部分：查看数据
- `show_session_data()` - 显示详细数据
- `export_session_data()` - 导出到 CSV

### 第5部分：交互式练习
- `interactive_session_creator()` - 交互式创建器

---

## 🚀 快速开始

### 步骤 1：启动 oTree 服务器

在**第一个**终端窗口运行：

```bash
cd "c:\Users\bao'jun'lin\Desktop\近期学习\game-theory-and-behavior"
otree devserver
```

你会看到：
```
Starting development server at http://127.0.0.1:8000/
```

### 步骤 2：运行练习脚本

在**第二个**终端窗口运行：

```bash
cd "c:\Users\bao'jun'lin\Desktop\近期学习\game-theory-and-behavior"
python otree_session_practice.py
```

### 步骤 3：选择练习模式

```
选择练习模式:
1. 查看所有可用的 session 配置
2. 创建囚徒困境 session (练习 1)
3. 创建多个游戏的 session (练习 2)
4. 交互式 session 创建器
5. 退出

请选择 (1-5):
```

---

## 📚 练习内容

### 练习 1：创建囚徒困境 Session

**目的**：理解基本的 session 创建流程

**步骤**：
1. 选择选项 `2`
2. 脚本会自动创建囚徒困境 session
3. 显示参与者链接
4. 复制链接到浏览器中测试

**预期输出**：
```
======================================================================
创建囚徒困境 Session
======================================================================

✓ Session 创建成功!
  - Session ID: abc123
  - 游戏配置: Chapter 1: Prisoner's Dilemma
  - 参与者数量: 2

======================================================================
Session 链接信息
======================================================================

管理界面:
  http://127.0.0.1:8000/admin

Session 管理:
  http://127.0.0.1:8000/Session/abc123

参与者链接 (请在新窗口中打开):
  玩家 1: http://127.0.0.1:8000/participant/xxxxx/
  玩家 2: http://127.0.0.1:8000/participant/yyyyy/
```

### 练习 2：创建多个游戏的 Session

**目的**：学会创建不同类型的游戏

**步骤**：
1. 选择选项 `3`
2. 观察不同游戏的创建过程
3. 注意每个游戏需要的玩家数量不同

**包含的游戏**：
- 选美比赛 (3 人)
- 第二价格拍卖 (4 人)

### 练习 3：交互式创建器

**目的**：完全自主控制 session 创建

**步骤**：
1. 选择选项 `4`
2. 从列表中选择游戏
3. 输入参与者数量
4. 选择是否打开浏览器
5. 选择是否导出数据

---

## 💡 使用技巧

### 技巧 1：在代码中使用函数

```python
from otree_session_practice import create_prisoner_dilemma_session

# 创建 session
session = create_prisoner_dilemma_session()

# 获取链接
from otree_session_practice import get_session_links
links = get_session_links(session)

# 打印链接
print(links['participant_urls'])
```

### 技巧 2：批量创建 Session

```python
from otree_session_practice import create_custom_session

# 创建多个囚徒困境 session
for i in range(3):
    session = create_custom_session('prisoner', 2)
    print(f"Session {i+1} 创建成功: {session.code}")
```

### 技巧 3：自动打开浏览器

```python
from otree_session_practice import (
    create_prisoner_dilemma_session,
    open_participant_links
)

session = create_prisoner_dilemma_session()
open_participant_links(session)  # 自动在新窗口打开
```

### 技巧 4：导出实验数据

```python
from otree_session_practice import (
    create_prisoner_dilemma_session,
    export_session_data
)

session = create_prisoner_dilemma_session()
# ... 玩家完成游戏后 ...
export_session_data(session, 'my_experiment.csv')
```

---

## 🎯 学习路径建议

### 初级（第1天）
1. 运行练习 1，创建一个囚徒困境 session
2. 在浏览器中测试两个玩家的交互
3. 查看生成的链接和数据

### 中级（第2-3天）
1. 尝试练习 2，创建不同游戏的 session
2. 比较不同游戏的玩家数量要求
3. 使用交互式创建器探索所有游戏

### 高级（第4天+）
1. 修改代码，添加新的功能
2. 创建自己的实验流程
3. 学习数据导出和分析

---

## 🔧 自定义练习

### 修改支付矩阵

在 `prisoner/models.py` 中修改收益：

```python
def set_payoff(self):
    payoff = {
        'Confess': {
            'Confess': 5,        # 修改这里
            'Remain silent': 0   # 和这里
        },
        'Remain silent': {
            'Confess': 10,       # 修改这里
            'Remain silent': 1   # 和这里
        }
    }
```

### 修改玩家数量

在 `settings.py` 中修改：

```python
{
    'name': 'prisoner',
    'display_name': "Chapter 1: Prisoner's Dilemma",
    'num_demo_participants': 4,  # 改为 4 个玩家
    'app_sequence': ['prisoner']
}
```

---

## ⚠️ 常见问题

### Q1: 提示 "Connection refused"

**原因**：otree devserver 没有运行

**解决**：先启动 `otree devserver`

### Q2: Session 创建失败

**原因**：可能是数据库问题

**解决**：运行 `otree resetdb` 重置数据库

### Q3: 找不到配置名称

**原因**：配置名称拼写错误

**解决**：先运行选项 1 查看所有可用的配置名称

---

## 📖 下一步学习

完成这个练习后，你可以：

1. **学习页面流程**：理解 `pages.py` 的工作原理
2. **修改模板**：自定义游戏界面
3. **添加新游戏**：创建自己的博弈论游戏
4. **数据分析**：学习如何分析实验数据

---

## 🎓 练习检查清单

使用这个检查清单追踪你的学习进度：

- [ ] 成功启动 otree devserver
- [ ] 运行练习 1，创建囚徒困境 session
- [ ] 在浏览器中完成一次游戏
- [ ] 查看管理界面中的数据
- [ ] 运行练习 2，创建不同游戏的 session
- [ ] 使用交互式创建器
- [ ] 成功导出数据到 CSV
- [ ] 修改代码，添加自定义功能

完成后，你就掌握了 oTree session 的基本操作！
