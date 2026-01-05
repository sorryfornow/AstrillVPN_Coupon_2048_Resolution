import numpy as np
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time
import random
import copy
import subprocess
import socket
import sys
import platform


class Engine:

    def __init__(self):
        self.size = 4
        self.board = [[0 for i in range(self.size)] for i in range(self.size)]
        self.score = 0
        self.numMoves = 0
        self.moveList = ['down', 'left', 'up', 'right']
        self.addRandBlock()
        self.addRandBlock()

    def setBoard(self, boardString):
        boardList = list(map(int, boardString.split(' ')))
        if len(boardList) != 16:
            raise ValueError("Invalid board string. It must contain 16 space-separated integers.")
        self.board = [boardList[i:i + self.size] for i in range(0, len(boardList), self.size)]
        self.score = 0
        self.numMoves = 0

    def scoreBonus(self, val):
        score = {
            2: 4, 4: 8, 8: 16, 16: 32, 32: 64, 64: 128, 128: 256,
            256: 512, 512: 1024, 1024: 2048, 2048: 4096, 4096: 8192,
            8192: 16384, 16384: 32768, 32768: 65536, 65536: 131072,
        }
        return score[val]

    def rotateBoard(self, board, count):
        rotated = [row[:] for row in board]
        for c in range(count):
            rotated = [[0 for i in range(self.size)] for i in range(self.size)]
            for row in range(self.size):
                for col in range(self.size):
                    rotated[self.size - col - 1][row] = board[row][col]
            board = rotated
        return rotated

    def makeMove(self, moveDir):
        if self.gameOver():
            return False

        board = self.board
        rotateCount = self.moveList.index(moveDir)
        moved = False

        if rotateCount:
            board = self.rotateBoard(board, rotateCount)

        merged = [[0 for i in range(self.size)] for i in range(self.size)]

        for row in range(self.size - 1):
            for col in range(self.size):
                currentTile = board[row][col]
                nextTile = board[row + 1][col]

                if not currentTile:
                    continue

                if not nextTile:
                    for x in range(row + 1):
                        board[row - x + 1][col] = board[row - x][col]
                    board[0][col] = 0
                    moved = True
                    continue

                if merged[row][col]:
                    continue

                if currentTile == nextTile:
                    if (row < self.size - 2 and nextTile == board[row + 2][col]):
                        continue

                    board[row + 1][col] *= 2
                    for x in range(row):
                        board[row - x][col] = board[row - x - 1][col]
                    board[0][col] = 0

                    merged[row + 1][col] = 1
                    self.score += self.scoreBonus(currentTile)
                    moved = True

        if rotateCount:
            board = self.rotateBoard(board, 4 - rotateCount)

        self.board = board

        if moved:
            self.numMoves += 1
            self.addRandBlock()
            return True
        else:
            return False

    def addRandBlock(self, val=None):
        avail = self.availableSpots()
        if avail:
            (row, column) = avail[random.randint(0, len(avail) - 1)]
            if random.randint(0, 9) == 9:
                self.board[row][column] = 4
            else:
                self.board[row][column] = 2

    def availableSpots(self):
        spots = []
        for row in enumerate(self.board):
            for col in enumerate(row[1]):
                if col[1] == 0:
                    spots.append((row[0], col[0]))
        return spots

    def gameOver(self):
        if self.availableSpots():
            return False

        for move in self.moveList:
            board = self.rotateBoard(copy.deepcopy(self.board), self.moveList.index(move))

            for row in range(self.size - 1):
                for col in range(self.size):
                    currentTile = board[row][col]
                    nextTile = board[row + 1][col]

                    if not currentTile:
                        continue

                    if not nextTile:
                        return False

                    if currentTile == nextTile:
                        if (row < self.size - 2 and nextTile == board[row + 2][col]):
                            continue
                        return False

        return True


def mcts_strategy(game, num_simulations):
    average_scores = {move: 0 for move in game.moveList}

    for move in average_scores.keys():
        total_score = 0
        num_valid_simulations = 0
        for _ in range(num_simulations):
            game_copy = copy.deepcopy(game)
            original_board = copy.deepcopy(game_copy.board)
            game_copy.makeMove(move)

            if original_board == game_copy.board:
                continue

            num_valid_simulations += 1

            while not game_copy.gameOver():
                top_row = game_copy.board[0]
                bottom_row = game_copy.board[-1]
                left_col = [row[0] for row in game_copy.board]
                right_col = [row[-1] for row in game_copy.board]

                if all(top_val >= bottom_val for top_val, bottom_val in zip(top_row, bottom_row)) and all(
                        left_val >= right_val for left_val, right_val in zip(left_col, right_col)):
                    random_move = random.choice(['up', 'left'])
                elif all(top_val >= bottom_val for top_val, bottom_val in zip(top_row, bottom_row)) and all(
                        right_val >= left_val for right_val, left_val in zip(right_col, left_col)):
                    random_move = random.choice(['up', 'right'])
                elif all(bottom_val >= top_val for bottom_val, top_val in zip(bottom_row, top_row)) and all(
                        left_val >= right_val for left_val, right_val in zip(left_col, right_col)):
                    random_move = random.choice(['down', 'left'])
                elif all(bottom_val >= top_val for bottom_val, top_val in zip(bottom_row, top_row)) and all(
                        right_val >= left_val for right_val, left_val in zip(right_col, left_col)):
                    random_move = random.choice(['down', 'right'])
                else:
                    random_move = random.choice(game_copy.moveList)

                valid_move = game_copy.makeMove(random_move)
                if not valid_move:
                    break

            total_score += game_copy.score

        average_scores[move] = total_score / num_valid_simulations if num_valid_simulations > 0 else 0

    best_move = max(average_scores, key=average_scores.get)
    return best_move


def get_game_container(html):
    soup = BeautifulSoup(html, 'html.parser')
    game_container = soup.find('div', class_='game-container')
    return str(game_container) if game_container else None


def get_board_state(html):
    soup = BeautifulSoup(html, 'html.parser')
    board = [[0] * 4 for _ in range(4)]
    tiles = soup.find_all(class_=lambda x: x and x.startswith('tile tile-'))

    for tile in tiles:
        classes = tile.get('class')
        for cls in classes:
            if cls.startswith('tile-') and not 'position' in cls and not 'new' in cls:
                value_string = cls.split('-')[1]
                if value_string.isdigit():
                    value = int(value_string)
                else:
                    continue
            elif cls.startswith('tile-position-'):
                position = cls.split('-')[2:]
                row = int(position[0]) - 1
                col = int(position[1]) - 1

        board[col][row] = value

    board = [str(cell) for row in board for cell in row]
    return ' '.join(board)


def check_debug_port(port=9222):
    """
    检查 Chrome 调试端口是否可用
    Check if Chrome debug port is available
    """
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex(('localhost', port))
    sock.close()
    return result == 0


def get_chrome_command():
    """
    根据操作系统返回启动 Chrome 的命令
    Return Chrome launch command based on OS
    """
    system = platform.system()
    
    if system == 'Darwin':  # macOS
        return '/Applications/Google\\ Chrome.app/Contents/MacOS/Google\\ Chrome --remote-debugging-port=9222 --user-data-dir=/tmp/chrome-debug'
    elif system == 'Windows':
        return '"C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe" --remote-debugging-port=9222 --user-data-dir=%TEMP%\\chrome-debug'
    else:  # Linux
        return 'google-chrome --remote-debugging-port=9222 --user-data-dir=/tmp/chrome-debug'


def kill_chrome():
    """
    关闭所有 Chrome 进程
    Kill all Chrome processes
    """
    system = platform.system()
    
    if system == 'Darwin':  # macOS
        subprocess.run(['pkill', '-9', 'Google Chrome'], capture_output=True)
    elif system == 'Windows':
        subprocess.run(['taskkill', '/F', '/IM', 'chrome.exe'], capture_output=True)
    else:  # Linux
        subprocess.run(['pkill', '-9', 'chrome'], capture_output=True)


def launch_chrome_debug():
    """
    尝试自动启动 Chrome 调试模式
    Try to launch Chrome in debug mode automatically
    """
    system = platform.system()
    
    if system == 'Darwin':  # macOS
        cmd = [
            '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
            '--remote-debugging-port=9222',
            '--user-data-dir=/tmp/chrome-debug'
        ]
    elif system == 'Windows':
        cmd = [
            'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
            '--remote-debugging-port=9222',
            '--user-data-dir=%TEMP%\\chrome-debug'
        ]
    else:  # Linux
        cmd = [
            'google-chrome',
            '--remote-debugging-port=9222',
            '--user-data-dir=/tmp/chrome-debug'
        ]
    
    try:
        subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except Exception as e:
        return False


def attach_to_chrome(port=9222):
    """
    连接到已经手动打开的 Chrome 浏览器
    Attach to an already opened Chrome browser
    """
    options = Options()
    options.add_experimental_option("debuggerAddress", f"localhost:{port}")
    driver = webdriver.Chrome(options=options)
    return driver


# ============== 主程序 / Main Program ==============

print("""
=====================================================
  2048 自动求解器 - 连接已打开的浏览器
  2048 Auto Solver - Attach to Existing Browser
=====================================================
""")

# 检查调试端口 / Check debug port
print("正在检查 Chrome 调试端口 (9222)...")
print("Checking Chrome debug port (9222)...")
print()

if check_debug_port(9222):
    print("✓ 端口 9222 已开启，Chrome 调试模式正常运行")
    print("✓ Port 9222 is open, Chrome debug mode is running")
else:
    print("✗ 端口 9222 未开启 / Port 9222 is not open")
    print()
    
    # 询问是否自动启动 / Ask to auto launch
    auto_launch = input("是否自动启动 Chrome？/ Auto launch Chrome? (y/n): ").strip().lower()
    
    if auto_launch == 'y':
        print()
        print("正在关闭现有 Chrome 进程...")
        print("Closing existing Chrome processes...")
        kill_chrome()
        time.sleep(2)
        
        print("正在启动 Chrome 调试模式...")
        print("Launching Chrome in debug mode...")
        if launch_chrome_debug():
            time.sleep(3)  # 等待 Chrome 启动 / Wait for Chrome to start
            
            if check_debug_port(9222):
                print()
                print("✓ Chrome 已成功启动！")
                print("✓ Chrome launched successfully!")
            else:
                print()
                print("✗ 自动启动失败，请手动启动")
                print("✗ Auto launch failed, please start manually")
                print()
                print("手动启动方法 / Manual launch method:")
                print("-" * 50)
                print(f"1. 关闭所有 Chrome / Close all Chrome windows")
                print(f"2. 运行命令 / Run command: {get_chrome_command()}")
                print("-" * 50)
                sys.exit(1)
        else:
            print()
            print("✗ 无法自动启动 Chrome")
            print("✗ Cannot auto launch Chrome")
            print()
            print("请手动启动 / Please start manually:")
            print("-" * 50)
            print(f"1. 关闭所有 Chrome / Close all Chrome: pkill -9 'Google Chrome'")
            print(f"2. 运行命令 / Run command: {get_chrome_command()}")
            print(f"3. 测试端口 / Test port: curl http://localhost:9222/json")
            print("-" * 50)
            sys.exit(1)
    else:
        print()
        print("请手动启动 Chrome 调试模式:")
        print("Please start Chrome in debug mode manually:")
        print("=" * 60)
        print()
        print("步骤 1 / Step 1 - 关闭所有 Chrome / Close all Chrome:")
        print("  pkill -9 'Google Chrome'")
        print()
        print("步骤 2 / Step 2 - 启动 Chrome / Launch Chrome (复制整行 / copy entire line):")
        print(f"  {get_chrome_command()}")
        print()
        print("步骤 3 / Step 3 - 验证端口 / Verify port (新终端窗口 / new terminal):")
        print("  curl http://localhost:9222/json")
        print("  (应返回 JSON 数据 / Should return JSON data)")
        print()
        print("=" * 60)
        sys.exit(0)

# 等待用户在 Chrome 中打开游戏页面 / Wait for user to open game page
print()
input("请在 Chrome 中打开 2048 游戏页面，然后按 Enter 继续...\nPlease open the 2048 game page in Chrome, then press Enter to continue...")

try:
    print()
    print("正在连接到 Chrome... / Connecting to Chrome...")
    driver = attach_to_chrome(9222)
    print(f"✓ 连接成功！/ Connected successfully!")
    print(f"  当前页面 / Current page: {driver.title}")
except Exception as e:
    print(f"✗ 连接失败 / Connection failed: {e}")
    print()
    print("请确保 Chrome 是用调试模式启动的")
    print("Please make sure Chrome was started in debug mode")
    sys.exit(1)

print()
print("开始自动玩游戏！按 Ctrl+C 停止")
print("Starting auto play! Press Ctrl+C to stop")
print("-" * 50)

game = Engine()
move_count = 0

try:
    while True:
        time.sleep(0.1)
        html = driver.page_source

        game_over_elements = driver.find_elements("css selector", "div.game-message.game-over")

        if game_over_elements:
            print()
            print("游戏结束！正在重新开始... / Game over! Restarting...")
            restart_button = driver.find_element("css selector", "a.restart-button")
            restart_button.click()
            time.sleep(1)
            move_count = 0
            continue

        game_container_html = get_game_container(html)
        if not game_container_html:
            print("找不到游戏容器，请确保页面上有 2048 游戏")
            print("Game container not found, please ensure 2048 game is on the page")
            time.sleep(1)
            continue

        board_state = get_board_state(game_container_html)
        game.setBoard(board_state)

        best_move = mcts_strategy(game, 130)
        move_count += 1

        print(f"[{move_count}] {best_move.upper():5} | {board_state}")

        body = driver.find_element("tag name", 'body')
        if best_move == 'up':
            body.send_keys(Keys.UP)
        elif best_move == 'down':
            body.send_keys(Keys.DOWN)
        elif best_move == 'left':
            body.send_keys(Keys.LEFT)
        elif best_move == 'right':
            body.send_keys(Keys.RIGHT)

except KeyboardInterrupt:
    print()
    print()
    print("已停止。浏览器保持打开状态。")
    print("Stopped. Browser remains open.")
