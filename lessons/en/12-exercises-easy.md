# Exercises: Easy ⭐

Try each exercise yourself first. Open the solution only when you are stuck, or to compare it with your own code.

### Staircase ⭐

Draw a staircase with 5 steps that goes up to the right.

**Tips:**

- One step is: up, turn right, forward, turn left.
- Use `repeat 5:` so you only write one step.
- Make every line 50 pixels long.

```solution
from gturtle import *
makeTurtle()

repeat 5:
    forward(50)
    right(90)
    forward(50)
    left(90)
```
![](images/ex-staircase.png)

### Pinwheel ⭐

Draw this pinwheel with four red triangles. Use `repeat` two times: one inside the other.

**Tips:**

- One triangle is `repeat 3:` with `forward(100)` and `right(120)`.
- Fill it red with `setFillColor("red")`, `startPath()` and `fillPath()`.
- Put the triangle into a second `repeat 4:` and turn `right(90)` after each triangle.

```solution
from gturtle import *
makeTurtle()

setFillColor("red")
repeat 4:
    startPath()
    repeat 3:
        forward(100)
        right(120)
    fillPath()
    right(90)
```
![](images/ex-pinwheel.png)

### Square Spiral ⭐

Draw a spiral made of straight lines. Every line is a little longer than the one before.

**Tips:**

- Store the length of the line in a variable: `size = 5`.
- After every line, turn `right(90)` and make the line longer: `size = size + 6`.
- Repeat this 50 times.

```solution
from gturtle import *
makeTurtle()

size = 5
repeat 50:
    forward(size)
    right(90)
    size = size + 6
```
![](images/ex-square-spiral.png)

### Three Shapes ⭐

Draw these three shapes: a yellow hexagon, a green half circle and a blue triangle.

**Tips:**

- Use `penUp()` and `setPos(x, y)` to go to each shape without drawing a line.
- Fill each shape with `setFillColor(...)`, `startPath()` and `fillPath()`. Because the pen is up, the shapes have no black border.
- A hexagon has 6 corners, so turn `right(60)`.
- A half circle is half of a circle: `repeat 36:` with `forward(4)` and `right(5)` turns 180 degrees.
- After the half circle the turtle looks down. Use that for the triangle that points to the left.

```solution
from gturtle import *
makeTurtle()
hideTurtle()
penUp()

# yellow hexagon
setPos(-220, -190)
setFillColor("yellow")
startPath()
repeat 6:
    forward(25)
    right(60)
fillPath()

# green half circle
setPos(40, 30)
setFillColor("lime")
startPath()
repeat 36:
    forward(4)
    right(5)
fillPath()

# blue triangle
setPos(230, 230)
setFillColor("blue")
startPath()
repeat 3:
    forward(40)
    right(120)
fillPath()
```
![](images/ex-three-shapes.png)

### Swiss Flag ⭐

Draw the Swiss flag: a white cross on red. Use `repeat 2` for each bar of the cross.

**Tips:**

- Paint the background with `clean("red")`.
- The cross is two white rectangles: one standing (60 wide, 200 high) and one lying (200 wide, 60 high).
- A rectangle is `repeat 2:` with `forward`, `right(90)`, `forward`, `right(90)`.
- Use `penUp()`, `setPos(x, y)` and `setFillColor("white")` with `startPath()` and `fillPath()`.
- The standing bar starts at (-30, -100), the lying bar at (-100, -30).

```solution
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
![](images/ex-swiss-cross.png)

### Traffic Light ⭐

Draw a traffic light: a black box with a red, a yellow and a green light.

**Tips:**

- Draw the box with `setFillColor("black")`, `startPath()` and `fillPath()`.
- Use `penUp()` before `setPos(x,y)`, so the turtle does not draw a line while it moves.
- A light is a big dot: `setPenColor("red")` and then `dot(90)`.
- The box goes from y = -165 to y = 165. Put the lights at y = 105, 0 and -105.

```solution
from gturtle import *
makeTurtle()
hideTurtle()

# the black box
penUp()
setPos(-60, -165)
setFillColor("black")
startPath()
repeat 2:
    forward(330)
    right(90)
    forward(120)
    right(90)
fillPath()

# the three lights
setPos(0, 105)
setPenColor("red")
dot(90)
setPos(0, 0)
setPenColor("yellow")
dot(90)
setPos(0, -105)
setPenColor("green")
dot(90)
```
![](images/ex-traffic-light.png)

### Times Table ⭐

Print the times table of 7 into the console: 7 x 1 = 7, 7 x 2 = 14, … up to 7 x 10 = 70.

**Tips:**

- Use a variable `i` that starts at 1 and grows by 1 in every repeat.
- Calculate the result with `number * i`.
- To print text and numbers together, turn the numbers into text with `str()`: `print(str(number) + " x " + str(i))`.
- Change `number = 7` to print a different times table.

```solution
from gturtle import *
makeTurtle()

number = 7
i = 1
repeat 10:
    print(str(number) + " x " + str(i) + " = " + str(number * i))
    i = i + 1
```
![](images/ex-times-table.png)
