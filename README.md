# 星港遗迹（Starport Ruins）— Choose Your Own Adventure CLI

A lightweight, dependency-free command-line **Choose Your Own Adventure** text game written in Python with AI assistance for MLH Global Hack Week: Open Source Week.

## Features

- **17 interconnected story scenes** across a derelict orbital starport (`天穹七号`), featuring multiple exploration paths.
- **Inventory & conditional branching**: collect key items (such as `应急脉冲电池`, `维护白名单权限`, `紧急破窗锤`, and `主控密钥卡`) to unlock alternate routes and endings.
- **5 distinct endings**: 2 victory endings (True Victory & Escape Victory) and 3 failure endings.
- **Zero external dependencies**: uses only the Python 3 standard library.

## How to Run

Make sure you have Python 3.8+ installed, then run:

\`\`\`bash
python adventure.py
\`\`\`

## Controls

- Enter the number corresponding to your chosen action and press `Enter`.
- Type `q` at any prompt to quit the game.
- After reaching an ending, enter `y` to replay or `n` to exit.
