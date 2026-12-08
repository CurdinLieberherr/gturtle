# Lesson 11: Flappy Bird Game

If we combine everything we have learned, we can code a game. Copy this code and you have a Flappy Bird game. Press the **space bar** to jump.

```python
from gturtle import *
from random import choice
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

def rectangle(x,y,h):
    setPos(x,y)
    setPenColor("black")
    setFillColor("black")
    startPath()
    repeat 2:
        forward(h)
        right(90)
        forward(30)
        right(90)
    fillPath()

jump = 9
vy = 9
box=300
size=300
y = 200

while True:
    rectangle(box,-250,size)
    box = box-5
    if box <= -200:
        box = 300
        size = choice([200,300,400])
    k = getKeyCode()
    if k == 32:
        vy = jump
    vy = vy - 0.4
    y = y +vy
    ball(0,y)
    delay(20)
    clear()
    if box < 20 and box > -20:
        fail = -200 + size + 20
    else:
        fail = -250

    if y < fail:
        clear("red")
        print("You Loose")
        break
```
