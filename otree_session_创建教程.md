# oTree Session 创建图文教程

## 🚀 最简单的方法：通过网页界面创建

为什么推荐网页界面？
- ✅ 适用于所有 oTree 版本
- ✅ 可视化操作，更直观
- ✅ 实时看到创建的 session
- ✅ 可以直接管理所有 session

---

## 📋 完整步骤（5分钟完成）

### 第1步：启动 oTree 服务器

打开终端/PowerShell/CMD：

```bash
cd "c:\Users\bao'jun'lin\Desktop\近期学习\game-theory-and-behavior"
otree devserver
```

**预期输出：**
```
Performing system checks...
System check identified no issues (0 silenced).
March 19, 2026 - 10:00:00
Django version 4.x.x, using settings 'settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

✅ **重要：保持这个终端窗口打开！**

---

### 第2步：打开管理界面

在浏览器中访问：
```
http://127.0.0.1:8000
```

你会看到 oTree 的欢迎页面。

---

### 第3步：创建 Session

#### 3.1 点击 "Sessions" 标签

在页面顶部找到并点击 **"Sessions"** 或 **"会话"**

#### 3.2 点击 "Create session" 或 "New session"

通常是一个大按钮。

#### 3.3 选择游戏配置

在下拉菜单中选择你想创建的游戏，例如：
```
Chapter 1: Prisoner's Dilemma
```

#### 3.4 设置参与者数量

对于囚徒困境，输入：`2`

#### 3.5 点击 "Create" 或 "Next"

完成创建！

---

### 第4步：获取玩家链接

创建成功后，你会看到：

```
Session: abc123
Created: March 19, 2026

Participant URLs:
Player 1: http://127.0.0.1:8000/participant/xxxxx/
Player 2: http://127.0.0.1:8000/participant/yyyyy/

Admin URL:
http://127.0.0.1:8000/Session/abc123
```

---

### 第5步：参与游戏

#### 5.1 打开玩家1的窗口

- 打开一个新的浏览器窗口
- 或者使用无痕模式（Ctrl+Shift+N）
- 粘贴玩家1的链接

#### 5.2 玩家1参与游戏

- 阅读游戏说明
- 选择决策：**Confess** 或 **Remain silent**
- 点击 **Submit**

#### 5.3 玩家1等待

玩家1完成后会看到等待页面：
```
Please wait for the other participant.
```

#### 5.4 打开玩家2的窗口

- 打开另一个新窗口
- 粘贴玩家2的链接
- 选择决策并提交

#### 5.5 查看结果

两个玩家都完成后，会自动跳转到结果页面！

---

## 🎯 界面截图说明

### 主界面

```
┌─────────────────────────────────────────┐
│ oTree                                   │
├─────────────────────────────────────────┤
│ [Sessions] [Demo] [Export] [Admin]      │
│                                         │
│ Welcome to oTree!                       │
│                                         │
│ Create a new session to get started.    │
│                                         │
│ [Create session]                        │
└─────────────────────────────────────────┘
```

### Sessions 列表

```
┌─────────────────────────────────────────┐
│ Sessions                                │
├─────────────────────────────────────────┤
│ [+ Create session]                      │
│                                         │
│ Session List:                           │
│                                         │
│ Chapter 1: Prisoner's Dilemma           │
│ Code: abc123                            │
│ Participants: 2/2                       │
│ Status: Complete                        │
│ [Results] [Data] [Delete]               │
└─────────────────────────────────────────┘
```

### 创建 Session

```
┌─────────────────────────────────────────┐
│ Create Session                          │
├─────────────────────────────────────────┤
│                                         │
│ Select game:                            │
│ ┌─────────────────────────────────┐    │
│ │ Chapter 1: Prisoner's Dilemma  ▼│    │
│ └─────────────────────────────────┘    │
│                                         │
│ Number of participants:                 │
│ ┌─────────┐                             │
│ │    2    │                             │
│ └─────────┘                             │
│                                         │
│ [Create]                                │
└─────────────────────────────────────────┘
```

---

## 💡 实用技巧

### 技巧1：快速复制链接

大多数浏览器支持：
- 右键点击链接 → "复制链接地址"
- 或使用快捷键 Ctrl+C（选中链接后）

### 技巧2：使用无痕模式

对于测试多玩家游戏：
- Chrome: Ctrl+Shift+N
- Firefox: Ctrl+Shift+P
- Edge: Ctrl+Shift+N

这样可以避免登录状态冲突。

### 技巧3：保持窗口打开

参与游戏时：
- 不要关闭玩家窗口
- 不要刷新页面（除非卡住了）
- 等待所有玩家完成

### 技巧4：查看结果

游戏完成后：
1. 回到 Sessions 页面
2. 找到你的 session
3. 点击 **"Results"** 查看详细结果
4. 点击 **"Data"** 或 **"Export"** 导出数据

---

## 🎮 不同游戏的玩家数量

| 游戏 | 玩家数 | 说明 |
|------|--------|------|
| prisoner | 2 | 囚徒困境 |
| beautyContest | 3 | 选美比赛 |
| secondPrice | 4 | 第二价格拍卖 |
| ultimatum | 2 | 最后通牒博弈 |
| trust | 2 | 信任博弈 |
| cournot | 2 | 古诺竞争 |
| battle | 2 | 性别之战 |
| public_goods | 3+ | 公共品博弈 |

---

## ⚠️ 常见问题

### Q1: 浏览器显示 "无法访问此网站"

**原因**：服务器没有启动

**解决**：
1. 检查终端中的 otree devserver 是否还在运行
2. 如果没有，重新启动：`otree devserver`

### Q2: 创建 session 时找不到游戏

**原因**：settings.py 中没有配置该游戏

**解决**：
1. 确认游戏文件夹存在（如 `prisoner/`）
2. 检查 settings.py 中的 SESSION_CONFIGS

### Q3: 玩家链接打不开

**原因**：可能是复制不完整

**解决**：
1. 确保复制了完整的链接（包括末尾的 /）
2. 手动输入：`http://127.0.0.1:8000/participant/xxxxx/`

### Q4: 一个玩家完成后卡住

**原因**：需要等待其他玩家

**解决**：
1. 正常现象，等待其他玩家完成
2. 打开另一个玩家窗口继续游戏

### Q5: 想重新开始游戏

**解决**：
1. 创建一个新的 session
2. 或删除旧 session 后重新创建

---

## 📊 查看结果和数据

### 在网页中查看

1. 访问 `http://127.0.0.1:8000`
2. 点击 **"Sessions"**
3. 找到你的 session
4. 点击 **"Results"** 查看详细结果
5. 点击 **"Data"** 查看数据表格

### 导出数据

在 Session 页面：
1. 点击 **"Export"** 或 **"Download"**
2. 选择格式（CSV, Excel 等）
3. 下载数据文件

---

## 🎓 下一步学习

完成基本操作后，你可以：

1. ✅ 尝试不同的游戏
2. ✅ 修改游戏参数（在 settings.py 中）
3. ✅ 查看和分析数据
4. ✅ 学习修改游戏规则
5. ✅ 创建自己的游戏

---

## 🚀 现在就开始！

运行新的练习脚本：
```bash
python otree_session_practice_v2.py
```

选择练习2（囚徒困境），跟着提示一步步操作！

祝你学习愉快！🎉
