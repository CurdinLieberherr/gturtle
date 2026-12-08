# Lesson 3: Coordinates

With `setPos(x,y)` you can place the turtle anywhere on the playground using coordinates.

![setPos(200, 150): from the middle (0, 0) go 200 to the right, then 150 up.](images/image13.png)

```python
from gturtle import *
makeTurtle()

#circle in the middle
setPos(0,0)
repeat 72:
    forward(2)
    right(5)

#triangle in top right corner
setPos(150, 150)
right(30)
repeat 3:
    forward(50)
    right(120)

#swiss cross in bottom right corner
setPos(150, -150)
left(30)
repeat 4:
    repeat 2:
        forward(30)
        right(90)
    forward(30)
    left(90)

#square in top left corner
setPos(-150, 150)
repeat 4:
    forward(50)
    right(90)

#octagon in bottom left corner
setPos(-150, -150)
repeat 8:
    forward(30)
    right(45)
```
![](images/image14.png)
