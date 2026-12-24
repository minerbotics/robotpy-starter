# 1. Python basics

[← Previous: 0](00-getting-started.md) | [Learning path](README.md) | [Next: 2 →](02-intermediate-python.md)

Work in your practice folder, not the actual robot code. Predict each example's output before running it. Try changing one thing at a time.

## 1A. Variables and types

A variable is a name for a value. Numbers can represent distances or speeds; strings hold text; booleans (`True` or `False`) represent yes/no information.

```python
team_number = 4827
distance_meters = 2.0
has_game_piece = False

print(team_number)
print(distance_meters + 1.5)
print(has_game_piece)
```

Challenge: create a second distance and print the total of both distances. Include the units in the message. Remember that `=` assigns a value, while `==` compares values.

**Checkpoint:** Explain why `2 + 3` is different from `"2" + "3"`.

## 1B. If, elif and else

An if statement makes a decision. Python uses indentation to tell which lines belong to the decision; use four spaces.

```python
distance_meters = 1.2

if distance_meters < 0.5:
    print("Too close")
elif distance_meters < 2.0:
    print("Nearby")
else:
    print("Far away")
```

Try 0.3, 0.5, 1.2 and 2.0. What happens exactly at a boundary? Use `and`, `or` and `not` to combine conditions.

```python
enabled = True
has_piece = False

if enabled and not has_piece:
    print("Would request intake")
else:
    print("Would not request intake")
```

This example only prints a message; it does not control hardware.

**Watch:** [CS50P Week 1: Conditionals](https://cs50.harvard.edu/python/weeks/1/). Use the lecture or the shorter resources on that page.

**Checkpoint:** Write a decision that prints one message when a practice sensor is active and another when it is not. Explain what happens for both values.

## 1C. Loops, lists and dictionaries

A loop repeats work. A list groups values; a dictionary looks up values by name.

```python
module_speeds = [0.2, 0.4, 0.3, 0.5]
for speed in module_speeds:
    print(speed)

for number in range(3):
    print(number)

sensors = {"intake": True, "elevator": False}
print(sensors["intake"])
```

A while loop repeats as long as its condition is true.

```python
remaining = 3
while remaining > 0:
    print(remaining)
    remaining = remaining - 1
print("Done")
```

A loop is useful for working through a collection. **Do not copy a while loop that waits for a sensor into robot code.** It can block the command scheduler and prevent other robot functions from running. Robot commands instead check conditions each scheduler cycle.

**Watch:** [CS50P Week 2: Loops](https://cs50.harvard.edu/python/weeks/2/).

**Checkpoint:** Write a loop that prints the name of every item in a list. Write a bounded countdown, and explain why the countdown stops.

## 1D. Functions

A function is a named piece of code. Parameters let it accept inputs. A return value lets it send a result back to the caller.

```python
def distance_traveled(speed_mps, seconds):
    return speed_mps * seconds

distance = distance_traveled(0.5, 4)
print(distance)
```

The result is 2.0 meters. Change the inputs and predict the new result.

Challenge: write `is_close(distance)` that returns True for distances under 0.5 meters and False otherwise. Test 0.3, 0.5 and 1.0.

**Read:** [Python tutorial: control flow and functions](https://docs.python.org/3/tutorial/controlflow.html). The Python documentation can be used as a reference rather than read cover to cover.

**Checkpoint:** Create a function that takes an input and returns a value. Explain the difference between `print` and `return`.

---

[← Previous: 0](00-getting-started.md) | [Learning path](README.md) | [Next: 2 →](02-intermediate-python.md)
