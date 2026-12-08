# Lesson 6: Variables

A variable stores information. You can give it any name you want.

```python
from gturtle import *
makeTurtle()
text = "Hello World!"
print(text)
```
```output
Hello World!
```

You can do the same with numbers and do calculations:

```python
from gturtle import *
makeTurtle()
a = 3
b = 2
print(a+b)
print(a*b)
print(a**b)
print(2*a+3*b)
```
```output
5, 6, 9, 12
```

You can also update a variable and overwrite it. The example below results in 10.

```python
from gturtle import *
makeTurtle()
a = 3
b = 2
a = 2 * (a + b)
print(a)
```
```output
10
```

You can also use the repeat statement. This prints every number from 1 to 10:

```python
from gturtle import *
makeTurtle()
a = 0
repeat 10:
    a = a + 1
    print(a)
```
```output
1 2 3 4 5 6 7 8 9 10
```

### Use calculations and variables for shapes

Remember: for a closed shape like the triangle, rectangle, pentagon or octagon, the turtle always has to turn 360 degrees in total to close the shape again. The following code draws a shape with as many corners as you set in the `corners` variable. Just change the variable to the number of corners you want.

```python
from gturtle import *
makeTurtle()
speed(-1)

#define the count of corners
corners = 5
#repeat for every corner
repeat corners:
    forward(50)
    #divide 360 with the count of corners
    right(360/corners)
```
```output
corners = 5 draws a pentagon.
```
