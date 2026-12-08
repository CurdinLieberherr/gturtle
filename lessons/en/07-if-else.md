# Lesson 7: If / else conditions

With if-else conditions you can ask the code questions.

```python
a = 10
b = 5

if a > b:
    print("a is bigger")
else:
    print("b is bigger")
```
```output
a is bigger
```

You can also have several conditions with `elif`.

```python
color = "red"

if color == "green":
    print("Go!")
elif color == "yellow":
    print("Careful!")
else:
    print("Stop!")
```
```output
Stop!
```

Now we can use this for the turtle. With `getX()` and `getY()` you get the turtle’s current position in the coordinate system. `while True:` is like a repeat loop that runs forever. The turtle never leaves the box.

```python
from gturtle import *
makeTurtle()

while True:
    x = getX()
    y = getY()
    print(x,y)
    if y > 200:
        right(130)
        forward(10)
    elif x > 300:
        right(95)
        forward(10)
    elif y < -200:
        right(130)
        forward(10)
    elif x < -300:
        right(130)
        forward(10)
    else:
        forward(5)
```
![](images/image24.png)
