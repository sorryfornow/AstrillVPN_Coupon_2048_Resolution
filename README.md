# 2048 自动求解器 / 2048 Auto Solver

一个使用 Monte Carlo Tree Search (MCTS) 算法自动玩 2048 游戏的 Python 脚本。通过连接到已打开的 Chrome 浏览器来绕过网站的反爬虫检测。

A Python script that automatically plays the 2048 game using Monte Carlo Tree Search (MCTS) algorithm. It bypasses anti-bot detection by attaching to an already opened Chrome browser.

---

## 目录 / Table of Contents

- [功能特点 / Features](#功能特点--features)
- [环境要求 / Requirements](#环境要求--requirements)
- [安装 / Installation](#安装--installation)
- [使用方法 / Usage](#使用方法--usage)
- [故障排除 / Troubleshooting](#故障排除--troubleshooting)
- [工作原理 / How It Works](#工作原理--how-it-works)

---

## 功能特点 / Features

- 🎮 使用 MCTS 算法智能决策 / Smart decision-making using MCTS algorithm
- 🔄 自动重启游戏 / Auto restart when game over
- 🌐 支持多平台 (macOS, Windows, Linux) / Cross-platform support
- 🛡️ 绕过反爬虫检测 / Bypass anti-bot detection
- 📊 实时显示游戏状态 / Real-time game state display

---

## 环境要求 / Requirements

### 系统要求 / System Requirements

- Python 3.8+
- Google Chrome 浏览器 / Google Chrome Browser
- ChromeDriver (版本需与 Chrome 匹配 / version must match Chrome)

### Python 依赖 / Python Dependencies

```
numpy
beautifulsoup4
selenium
```

---

## 安装 / Installation

### 1. 克隆或下载项目 / Clone or Download

```bash
git clone https://github.com/yourusername/2048-solver.git
cd 2048-solver
```

或直接下载 `main_attach.py` 文件。

Or directly download the `main_attach.py` file.

### 2. 创建虚拟环境 (推荐) / Create Virtual Environment (Recommended)

```bash
# 创建虚拟环境 / Create virtual environment
python -m venv venv

# 激活虚拟环境 / Activate virtual environment
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

### 3. 安装依赖 / Install Dependencies

```bash
pip install numpy beautifulsoup4 selenium
```

或使用 requirements.txt / Or use requirements.txt:

```bash
pip install -r requirements.txt
```

### 4. 安装 ChromeDriver

#### 方法 1: 使用 webdriver-manager (推荐) / Method 1: Using webdriver-manager (Recommended)

```bash
pip install webdriver-manager
```

脚本会自动管理 ChromeDriver。

The script will automatically manage ChromeDriver.

#### 方法 2: 手动安装 / Method 2: Manual Installation

1. 查看 Chrome 版本 / Check Chrome version:
   - 打开 Chrome → 设置 → 关于 Chrome
   - Open Chrome → Settings → About Chrome

2. 下载对应版本 / Download matching version:
   - https://chromedriver.chromium.org/downloads
   - https://googlechromelabs.github.io/chrome-for-testing/

3. 将 chromedriver 添加到 PATH / Add chromedriver to PATH

---

## 使用方法 / Usage

### 快速开始 / Quick Start

```bash
python main_attach.py
```

脚本会自动引导你完成以下步骤：

The script will guide you through the following steps:

### 详细步骤 / Detailed Steps

#### 步骤 1: 启动 Chrome 调试模式 / Step 1: Launch Chrome in Debug Mode

**macOS:**
```bash
# 先关闭所有 Chrome / First close all Chrome
pkill -9 "Google Chrome"

# 启动调试模式 / Launch in debug mode
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --remote-debugging-port=9222 --user-data-dir=/tmp/chrome-debug
```

**Windows:**
```cmd
:: 先关闭所有 Chrome / First close all Chrome
taskkill /F /IM chrome.exe

:: 启动调试模式 / Launch in debug mode
"C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir=%TEMP%\chrome-debug
```

**Linux:**
```bash
# 先关闭所有 Chrome / First close all Chrome
pkill -9 chrome

# 启动调试模式 / Launch in debug mode
google-chrome --remote-debugging-port=9222 --user-data-dir=/tmp/chrome-debug
```

#### 步骤 2: 验证端口 / Step 2: Verify Port

打开新终端窗口 / Open a new terminal:

```bash
curl http://localhost:9222/json
```

如果返回 JSON 数据，说明成功。

If it returns JSON data, it's successful.

#### 步骤 3: 打开游戏页面 / Step 3: Open Game Page

在刚才启动的 Chrome 中访问 2048 游戏页面：

Open the 2048 game page in the Chrome you just launched:

- https://www.astrill.com/coupon-code
- https://www.getastr.com/coupon-code
- https://play2048.co/
- 或其他 2048 游戏网站 / Or any other 2048 game website

#### 步骤 4: 运行脚本 / Step 4: Run Script

```bash
python main_attach.py
```

按 Enter 后脚本会自动开始玩游戏。

Press Enter and the script will start playing automatically.

#### 步骤 5: 停止 / Step 5: Stop

按 `Ctrl+C` 停止脚本，浏览器会保持打开状态。

Press `Ctrl+C` to stop the script, browser will remain open.

---

## 故障排除 / Troubleshooting

### 问题 1: 端口连接失败 / Issue 1: Port Connection Failed

**错误信息 / Error:**
```
curl: (7) Failed to connect to localhost port 9222
```

**解决方案 / Solution:**

1. 确保所有 Chrome 进程已关闭：
   Make sure all Chrome processes are closed:
   ```bash
   pkill -9 "Google Chrome"  # macOS
   taskkill /F /IM chrome.exe  # Windows
   ```

2. 使用 `--user-data-dir` 参数重新启动：
   Restart with `--user-data-dir` parameter:
   ```bash
   /Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --remote-debugging-port=9222 --user-data-dir=/tmp/chrome-debug
   ```

### 问题 2: 显示 "Opening in existing browser session" / Issue 2: Shows "Opening in existing browser session"

**原因 / Cause:**
已有 Chrome 实例在运行。

An existing Chrome instance is running.

**解决方案 / Solution:**
强制关闭所有 Chrome 后重试。

Force close all Chrome and retry.

### 问题 3: 找不到游戏容器 / Issue 3: Game Container Not Found

**错误信息 / Error:**
```
找不到游戏容器，请确保页面上有 2048 游戏
Game container not found, please ensure 2048 game is on the page
```

**解决方案 / Solution:**

1. 确保游戏页面已完全加载 / Make sure the game page is fully loaded
2. 确保页面上有标准的 2048 游戏 / Make sure there's a standard 2048 game on the page
3. 有些网站可能有不同的 HTML 结构 / Some websites may have different HTML structures

### 问题 4: ChromeDriver 版本不匹配 / Issue 4: ChromeDriver Version Mismatch

**错误信息 / Error:**
```
SessionNotCreatedException: Message: session not created: This version of ChromeDriver only supports Chrome version XX
```

**解决方案 / Solution:**

下载与你的 Chrome 版本匹配的 ChromeDriver：

Download ChromeDriver matching your Chrome version:

1. 查看 Chrome 版本: `chrome://version`
2. 下载对应版本: https://chromedriver.chromium.org/downloads

---

## 工作原理 / How It Works

### 技术架构 / Technical Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  Python Script  │────▶│  Selenium       │────▶│  Chrome (Debug) │
│  (MCTS AI)      │◀────│  WebDriver      │◀────│  Port 9222      │
└─────────────────┘     └─────────────────┘     └─────────────────┘
         │                                               │
         │              ┌─────────────────┐              │
         └─────────────▶│  2048 Game      │◀─────────────┘
                        │  (Web Page)     │
                        └─────────────────┘
```

### MCTS 算法 / MCTS Algorithm

1. **选择 (Selection)**: 对每个可能的移动方向进行评估
2. **模拟 (Simulation)**: 对每个移动进行 130 次随机模拟
3. **评估 (Evaluation)**: 计算每个移动的平均得分
4. **决策 (Decision)**: 选择平均得分最高的移动

1. **Selection**: Evaluate each possible move direction
2. **Simulation**: Run 130 random simulations for each move
3. **Evaluation**: Calculate average score for each move
4. **Decision**: Choose the move with highest average score

### 为什么使用调试模式连接 / Why Use Debug Mode Connection

- 🛡️ 绕过反爬虫检测 / Bypass anti-bot detection
- 🔐 可以手动登录后再让脚本接管 / Can login manually before script takes over
- 🖥️ 可以看到游戏实时进行 / Can watch the game in real-time
- ⚡ 浏览器保持原有 cookies 和会话 / Browser keeps existing cookies and sessions

---

## 文件结构 / File Structure

```
2048-solver/
├── main_attach.py      # 主脚本 / Main script
├── README.md           # 说明文档 / Documentation
└── requirements.txt    # 依赖列表 / Dependencies
```

---

## 配置参数 / Configuration

在 `main_attach.py` 中可以调整以下参数：

You can adjust the following parameters in `main_attach.py`:

| 参数 / Parameter | 默认值 / Default | 说明 / Description |
|------------------|------------------|---------------------|
| `num_simulations` | 130 | MCTS 模拟次数，越大越慢但更准确 / MCTS simulations, higher is slower but more accurate |
| `port` | 9222 | Chrome 调试端口 / Chrome debug port |
| `time.sleep(0.1)` | 0.1 | 每步之间的延迟(秒) / Delay between moves (seconds) |

---

## 许可证 / License

MIT License

---

## 贡献 / Contributing

欢迎提交 Issue 和 Pull Request！

Issues and Pull Requests are welcome!
