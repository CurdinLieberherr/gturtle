# Lesson 4: Colors

You can draw in colors by changing the pen color with `setPenColor()`.

```python
from gturtle import *
makeTurtle()

setPenColor("red")
forward(100)
right(90)
setPenColor("blue")
forward(100)
right(90)
setPenColor("yellow")
forward(100)
right(90)
setPenColor("green")
forward(100)
```
![](images/image15.png)

You can also decide not to draw a line with `penUp()`, and draw a line again with `penDown()`.

```python
from gturtle import *
makeTurtle()


repeat 5:
    forward(10)
    penUp()
    forward(10)
    penDown()
```
![](images/image16.png)

You can also make dots with the command `dot()`. Combine it with `penUp()` to draw only dots.

```python
from gturtle import *
makeTurtle()
penUp()
setPenColor("red")
forward(100)
dot(40)
right(90)
setPenColor("blue")
forward(100)
dot(40)
right(90)
setPenColor("yellow")
forward(100)
dot(40)
right(90)
setPenColor("green")
forward(100)
dot(40)
right(90)
```
![](images/image17.png)

With `setFillColor("green")`, `startPath()` and `fillPath()` you can fill any shape you want.

```python
from gturtle import *
makeTurtle()

setFillColor("yellow")
startPath()
repeat 5:
    forward(100)
    right(145)
fillPath()
```
![](images/image18.png)

With `penUp()` the outline becomes invisible. You can also draw several shapes in different colors.

```python
from gturtle import *
makeTurtle()
penUp()
setFillColor("yellow")
startPath()
repeat 5:
    forward(50)
    right(145)
fillPath()
setPos(100,100)
setFillColor("darkcyan")
startPath()
repeat 4:
    forward(50)
    right(90)
fillPath()
```
![](images/image19.png)

You can even draw a palm tree:

```python
from gturtle import *
makeTurtle()

setFillColor("saddlebrown")
startPath()
repeat 2:
    forward(100)
    right(90)
    forward(20)
    right(90)
fillPath()

forward(100)
right(90)
forward(10)
left(180)

setFillColor("green")
repeat 6:
    startPath()
    repeat 2:
        repeat 10:
            forward(12)
            right(4)
        right(140)
    fillPath()
    right(30)
```
![](images/image20.png)

You can clear the drawing area with the command `clean()`, or fill the background with a specific color, for example `clean("red")`. Then you can draw the Swiss flag with the following code.

```python
from gturtle import *
makeTurtle()

clean("red")
setPenColor("white")
setFillColor("white")
startPath()
repeat 4:
    repeat 2:
        forward(50)
        right(90)
    forward(50)
    left(90)
fillPath()
```
![](images/image21.png)

![All the color names you can use with gturtle.](images/image22.png)
