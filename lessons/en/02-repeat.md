# Lesson 2: Repeat Commands

With a `repeat` command you can tell the program to repeat the indented section below it. Here are the shape examples again, written with repeat commands.

```python
from gturtle import *
makeTurtle()

repeat 4:
    forward(50)
    right(90)
```
![](images/image1.png)

```python
from gturtle import *
makeTurtle()

right(30)
repeat 3:
    forward(50)
    right(120)
```
![](images/image2.png)

```python
from gturtle import *
makeTurtle()

repeat 4:
    forward(50)
    right(90)
    forward(50)
    right(90)
    forward(50)
    left(90)
```
![](images/image3.png)

```python
from gturtle import *
makeTurtle()

repeat 4:
    repeat 2:
        forward(50)
        right(90)
    forward(50)
    left(90)
```
![](images/image5.png)

```python
from gturtle import *
makeTurtle()

repeat 6:
    forward(50)
    right(60)
```
![](images/image6.png)

```python
from gturtle import *
makeTurtle()

repeat 8:
    forward(50)
    right(45)
```
![](images/image7.png)

![For an octagon, each turn = 360° ÷ 8 = 45°. After 8 turns the turtle has turned 360°, one full rotation.](images/image8.png)

```python
from gturtle import *
makeTurtle()

repeat 20:
    forward(50)
    right(18)
```
![](images/image9.png)

```python
from gturtle import *
makeTurtle()

repeat 72:
    forward(5)
    right(5)
```
![360 / 72 = 5](images/image10.png)

### More advanced shape exercises

```python
from gturtle import *
makeTurtle()
speed(-1)

#each repeat makes one full leaf
repeat 6:
    #repeat bow 2 times to get a leaf
    repeat 2:
        #this makes one bow
        repeat 18:
            forward(5)
            right(5)
        right(90)
    #this defines the direction
    #of the following leaf
    right(60)
```
![](images/image11.png)

```python
from gturtle import *
makeTurtle()
speed(-1)

#each repeat makes one full leaf
repeat 18:
    #repeat bow 2 times to get a leaf
    repeat 2:
        #this makes one bow
        repeat 18:
            forward(5)
            right(5)
        right(90)
    #this defines the direction
    #of the following leaf
    right(20)
```
![](images/image12.png)

Do you see that the number of leaves multiplied by the last angle always equals 360 to get a full flower? You can increase the number of leaves as much as you want. The maximum would be 360, and then the last angle would be 1 degree.
