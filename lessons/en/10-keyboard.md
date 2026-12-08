# Lesson 10: Keyboard Commands

With the function `getKeyCode()` you get the key code of the keyboard button that was pressed. Then you can steer the turtle with the code below. Before the program recognizes your key presses, you have to click on the drawing area once.

![Key codes: ← = 37, ↑ = 38, → = 39, ↓ = 40, Space = 32.](images/image29.png)

```python
from gturtle import *
makeTurtle()

while True:
    k = getKeyCode()
    if k == 37:
        left(90)
    if k == 39:
        right(90)
    else:
        forward(10)
    delay(20)
```
![No key: forward(10) again and again. Right arrow → right(90). Left arrow ← left(90).](images/image30.png)
