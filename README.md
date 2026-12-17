# 🎮 You and Me 🌅  
*A very, very simple Pygame platformer – 100% AI-generated*  

## About the Project  
**You and Me** is a **proof of concept**, not a polished game. It’s a **very simple** platformer built with **Pygame**, created entirely through AI generation. The goal was never to make something "enjoyable" as a game, but rather to experiment with AI-assisted game development and see how far prompting alone could take the project.  

### Features (if you can call them that):  
- Basic platformer mechanics (walk, jump, reach the end of the level)  
- A gradient sky with a moving sun ☀️  
- Fireworks when you complete a level 🎆  

## AI-Generated Project 🤖  
This project is **100% AI-generated** – I have only:  
✅ Provided prompts  
✅ Tested functionality  
✅ Edited the PNG assets (which were also AI-generated)  

Everything else, including logic, structure, and mechanics, was created by AI.  

## How to Play  
- Use **arrow keys** to move
- Use **Space** to jump if you need to cross tall grass (green block)
- Walk to the right until you reach the end  
- Fireworks will go off 🎇  
- That’s it. Really.  

## Installation and running the game

You need Python 3.10 or later and a desktop with a graphical display.
Download or clone the full repository, including the PNG sprites. The only
Python dependency is Pygame; `pygame.freetype` ships with it.

From the repository folder on Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

On macOS or Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

No extra fonts, account, or network connection are needed after installation.
If your newest Python version has no Pygame wheel for your platform, try Python
3.12, which was used for the Linux smoke test.

To run the display-free startup test, use the same environment and run
`python -m unittest discover -s tests` from the repository folder.

## Why?

This is a small experiment in AI-generated code and game development, not a
polished game.
