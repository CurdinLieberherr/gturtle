# Lesson 8: Functions

With a function you can store commands under a name and give them a variable.

```python
from gturtle import *
makeTurtle()

def square(size):
    repeat 4:
        forward(size)
        right(90)

square(5)
square(10)
square(15)
square(20)
square(25)
square(30)
square(35)
square(40)
square(45)
square(50)
square(55)
square(60)
```
![](images/image25.png)

You can also do this with a repeat and store the size in a variable.

```python
from gturtle import *
makeTurtle()

def square(size):
    repeat 4:
        forward(size)
        right(90)

size = 5
repeat 50:
    square(size)
    size = size + 5
```
![](images/image26.png)

A function can also take several variables, for example the x and y position, width, height and color.

```python
from gturtle import *
makeTurtle()

def rectangle(x,y,w,h,color):
    setPos(x,y)
    setPenColor(color)
    setFillColor(color)
    startPath()
    repeat 2:
        forward(h)
        right(90)
        forward(w)
        right(90)
    fillPath()


rectangle(-100,-50,200,50, "blue")
rectangle(-100,0,30,50, "red")
rectangle(-50,0,30,50, "red")
rectangle(0,0,30,50, "red")
rectangle(50,0,30,50, "red")
left(30)
rectangle(-100,50,150,20,"green")
```
![](images/image27.png)
