# 2. Reading bigger programs

[← Previous: 1](01-python-basics.md) | [Learning path](README.md) | [Next: 3 →](03-git-and-vscode.md)

## 2A. Objects, classes and imports

A class describes a type of object. An object is an instance of that class, with its own data and methods. A module is a Python file containing code you can import.

Create `practice_sensor.py` in your practice folder:

```python
class PracticeSensor:
    def __init__(self, detected=False):
        self.detected = detected

    def has_piece(self):
        return self.detected
```

Create `run_sensor.py` beside it:

```python
from practice_sensor import PracticeSensor

sensor = PracticeSensor()
print(sensor.has_piece())
sensor.detected = True
print(sensor.has_piece())
```

Run `run_sensor.py`. Expect False, then True. `self` refers to the particular object on which the method is called. An important robot-code pattern is creating a subsystem object and then calling its methods.

**Watch:** [CS50P Week 8: Object-Oriented Programming](https://cs50.harvard.edu/python/weeks/8/) (start with classes and objects); [Week 4: Libraries](https://cs50.harvard.edu/python/weeks/4/). You do not need every advanced feature.

**Checkpoint:** Explain the difference between a class and an object. Create two sensors with different states and print the state of each.

## 2B. Errors, debugging and tests

Errors are normal. Read the last line of a Python traceback first, then look for the file and line number pointing to your code. A SyntaxError means Python could not understand the code; a NameError can mean a variable is misspelled; a TypeError often means a value has an unexpected type.

In a practice file, deliberately misspell a variable, run it, read the error and fix it. Next, set a breakpoint by clicking to the left of a line number in VS Code. Press F5, select Python Debugger if prompted, and look at the variables when the program pauses.

A test is code that checks expected behavior.

```python
def is_close(distance):
    return distance < 0.5

assert is_close(0.3) is True
assert is_close(0.5) is False
assert is_close(1.0) is False
print("Checks passed")
```

Change the condition to `<=` and observe the failed check. Restore the correct condition.

**Watch:** [CS50P Week 3: Exceptions](https://cs50.harvard.edu/python/weeks/3/) and [Week 5: Unit Tests](https://cs50.harvard.edu/python/weeks/5/).

**Checkpoint:** Identify a faulty line using a traceback, then show a test passing and failing. Explain why we test boundaries, not only typical inputs.

---

[← Previous: 1](01-python-basics.md) | [Learning path](README.md) | [Next: 3 →](03-git-and-vscode.md)
