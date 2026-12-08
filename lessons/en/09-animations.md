# Lesson 9: Animations

You can animate a shape by drawing it, clearing it and drawing it again. By doing this in a loop you create a movie. The `clear()` function clears the drawing, and `delay(100)` makes a short pause so it is not too fast. Also use `hideTurtle()` so the turtle is hidden and the drawings appear instantly.

```python
from gturtle import *
makeTurtle()
hideTurtle()

def ball(x,y):
    setPos(x,y)
    setPenColor("blue")
    setFillColor("blue")
    startPath()
    repeat 72:
        forward(2)
        right(5)
    fillPath()

x = 0
while True:
    ball(x,0)
    delay(100)
    x = x + 5
    clear()
```
![The blue ball moves to the right.](images/image28.png)
