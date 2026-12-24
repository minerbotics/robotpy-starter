# 0. Your first program

[Learning path](README.md) | [Next: 1 →](01-python-basics.md)

**Goal:** Write a program in a file and run it yourself.

1. Install [Python](https://www.python.org/downloads/) and [standard VS Code](https://code.visualstudio.com/Download). Our current starter uses 64-bit Python 3.14 on the desktop. Ask a mentor which version to install if that changes at kickoff.

2. Install the Microsoft Python extension in VS Code. Open Extensions using the icon on the left; search for Python and choose the Microsoft extension.

3. Create a folder named `python-practice` outside the robot repository. In VS Code, select File → Open Folder and choose it.

4. Create a file called `hello.py`. Type this, save it, and click Run Python File (or use the terminal commands below). If VS Code asks which interpreter to use, select the installed Python 3.14. Save with Ctrl+S on Windows or Cmd+S on Mac.

```python
print("Hello, Minerbotics!")
```

If you prefer the terminal, open Terminal → New Terminal in VS Code. The terminal is a text interface for telling your computer to run commands. Run the command for your operating system.

Windows (PowerShell):

```powershell
py -3.14 hello.py
```

macOS:

```bash
python3.14 hello.py
```

The output should be `Hello, Minerbotics!`. Change the message, save and run again.

**Learn:** [VS Code's Python beginner tutorial](https://code.visualstudio.com/docs/python/python-tutorial). [CS50P Week 0: Functions and Variables – video, notes and exercises](https://cs50.harvard.edu/python/weeks/0/). Start with the beginning of the lecture; pause and type along.

**Checkpoint / skip test:** Can you create a Python file, print your own message, run it and explain the difference between the editor and the terminal?

---

[Learning path](README.md) | [Next: 1 →](01-python-basics.md)
