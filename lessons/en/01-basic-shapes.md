# Lesson 1: Basic Shapes

With `forward()`, `right()` and `left()` you can draw shapes. The `forward()` command draws a line depending on your input: `forward(100)` draws a line 100 pixels long, whereas `forward(10)` draws a shorter line, only 10 pixels long. The command `right()` lets you turn the turtle’s direction in degrees. With `right(90)` you turn the turtle by 90 degrees and with `right(180)` you turn it 180 degrees.

### Examples

```python
from gturtle import *
makeTurtle()

forward(50)
right(90)
forward(50)
right(90)
forward(50)
right(90)
forward(50)
```
![](images/image1.png)

```python
from gturtle import *
makeTurtle()

right(30)
forward(100)
right(120)
forward(100)
right(120)
forward(100)
```
![](images/image2.png)

```python
from gturtle import *
makeTurtle()

forward(50)
right(90)
forward(50)
right(90)
forward(50)
left(90)
forward(50)
right(90)
forward(50)
right(90)
forward(50)
left(90)
forward(50)
right(90)
forward(50)
right(90)
forward(50)
left(90)
forward(50)
right(90)
forward(50)
right(90)
forward(50)
left(90)
```
![](images/image3.png)

The geometry of the triangle can be explained with the following graph.

![The turtle starts facing up. right(30) gives a 60° angle at the start; each right(120) leaves a 60° angle inside the triangle.](images/image4.png)
