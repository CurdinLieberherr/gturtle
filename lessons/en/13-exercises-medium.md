# Exercises: Medium ⭐⭐

These exercises need more steps: functions, variables and a good plan before you start.

### Sun ⭐⭐

Draw a sun on a blue sky: a yellow circle with 12 orange rays.

**Tips:**

- Paint the sky with `clear("skyblue")`.
- A ray is a line out and back again: `forward(170)` and then `forward(-170)`.
- 12 rays fill a full circle, so turn `right(360 / 12)` after each ray.
- New command: `setPenWidth(6)` makes the lines thicker.
- Draw the rays first and the big yellow `dot(200)` last, so it covers the middle.

```solution
from gturtle import *
makeTurtle()
hideTurtle()
clear("skyblue")

# the rays
setPenColor("orange")
setPenWidth(6)
repeat 12:
    forward(170)
    forward(-170)
    right(360 / 12)

# the sun
setPenColor("yellow")
dot(200)
```
![](images/ex-sun.png)

### House ⭐⭐

Draw a house with a roof, a door and two windows. Write a function for the rectangles, so you can use it four times.

**Tips:**

- Make a function `rectangle(x, y, w, h, color)` like in Lesson 8.
- Start the function with `penUp()` and `setPos(x, y)`.
- The roof is a triangle: turn `right(30)` first, then `repeat 3:` with `forward(200)` and `right(120)`. Turn back with `left(30)` at the end.
- Draw the wall first, then the door and windows on top of it.

```solution
from gturtle import *
makeTurtle()
hideTurtle()

def rectangle(x, y, w, h, color):
    penUp()
    setPos(x, y)
    setFillColor(color)
    startPath()
    repeat 2:
        forward(h)
        right(90)
        forward(w)
        right(90)
    fillPath()

def roof(x, y, w, color):
    penUp()
    setPos(x, y)
    setFillColor(color)
    startPath()
    right(30)
    repeat 3:
        forward(w)
        right(120)
    left(30)
    fillPath()

rectangle(-100, -150, 200, 150, "khaki")     
roof(-100, 0, 200, "firebrick")              
rectangle(-25, -150, 50, 90, "saddlebrown")   
rectangle(-80, -70, 40, 40, "lightblue")
rectangle(40, -70, 40, 40, "lightblue")
```
![](images/ex-house.png)

### Row of Shapes ⭐⭐

Draw six shapes next to each other: a triangle, a square, a pentagon, a hexagon, a heptagon and an octagon.

**Tips:**

- Write a function `polygon(corners, size)` that draws one shape. Remember from Lesson 6: turn `right(360 / corners)`.
- Use a variable `corners` that starts at 3 and grows by 1 after every shape.
- Use another variable `x` for the position, and move 140 pixels to the right after every shape.

```solution
from gturtle import *
makeTurtle()
hideTurtle()

def polygon(corners, size):
    repeat corners:
        forward(size)
        right(360 / corners)

x = -420
corners = 3
repeat 6:
    penUp()
    setPos(x, -50)
    penDown()
    polygon(corners, 50)
    x = x + 140
    corners = corners + 1
```
![](images/ex-polygon-row.png)

### Clock ⭐⭐

Draw a clock face with 12 dots for the hours. The hands show 3 o'clock.

**Tips:**

- A ring is two dots: a big black `dot(440)` and a slightly smaller white `dot(425)` on top.
- For the hour dots, stay in the middle: go `forward(180)`, make a `dot(20)`, come back with `forward(-180)` and turn `right(30)`.
- Use `penUp()` for the hour dots and `penDown()` again for the hands.
- The minute hand points up (12), the hour hand points right (3).

```solution
from gturtle import *
makeTurtle()
hideTurtle()

# the ring
setPenColor("black")
dot(440)
setPenColor("white")
dot(425)

# 12 dots for the hours
penUp()
setPenColor("black")
repeat 12:
    forward(180)
    dot(20)
    forward(-180)
    right(30)

# the hands
penDown()
setPenWidth(6)
setPenColor("red")
forward(150)      # minute hand: 12
forward(-150)
right(90)
setPenColor("blue")
forward(100)      # hour hand: 3
```
![](images/ex-clock.png)

### Sparkling Stars ⭐⭐

Draw four yellow stars with four points each, in different sizes.

**Tips:**

- Write a function `star(x, y, size)`, so you can draw all four stars with the same code.
- Start at the top point and turn `right(170)`. Then go around the star: `repeat 4:` with `forward(size)`, `left(70)`, `forward(size)`, `right(160)`.
- At the end turn back with `left(170)`, so the turtle looks up again for the next star.
- Fill the stars yellow and use `penUp()`, so they have no border.
- Then call the function four times, e.g. `star(0, -40, 110)` for the big star.

```solution
from gturtle import *
makeTurtle()
hideTurtle()
penUp()
setFillColor("yellow")

def star(x, y, size):
    setPos(x, y + size)      # start at the top point
    right(170)
    startPath()
    repeat 4:
        forward(size)
        left(70)
        forward(size)
        right(160)
    fillPath()
    left(170)                # look up again for the next star

star(0, -40, 110)
star(-250, 170, 30)
star(220, 160, 55)
star(-200, -160, 65)
```
![](images/ex-stars.png)

### House in One Line ⭐⭐

Draw this house in one go: without lifting the pen and without drawing a line twice.

**Tips:**

- Plan the way on paper first: start at the bottom left corner and end at the bottom right corner.
- The walls are 100 long. The diagonals in the square are longer: `forward(141.4)`.
- For a diagonal, turn 135 degrees, e.g. `right(135)`.
- The roof is a triangle with sides of 100: turn `right(75)` to start it, and `right(120)` at the top.
- Use `setPenColor("blue")`.

```solution
from gturtle import *
makeTurtle()
hideTurtle()
setPenColor("blue")
penUp()
setPos(-50, -100)
penDown()

forward(100)      
right(90)
forward(100)     
right(135)
forward(141.4)    
left(135)
forward(100)    
left(135)
forward(141.4)  
right(75)
forward(100)   
right(120)
forward(100)   
right(30)
forward(100)   
```
![](images/ex-house-one-line.png)

### Turning Flower ⭐⭐

Draw a turquoise flower with 6 leaves on a cornsilk background and let it turn slowly, forever.

**Tips:**

- Put the drawing of the flower into a function `flower()`.
- Use `clear("cornsilk")` to paint the background.
- Draw each leaf like the flower in Lesson 2 and fill it with `startPath()` and `fillPath()`.
- In a `while True:` loop: draw the flower, wait a little with `delay(20)`, clear, and turn with `right(1)`.

```solution
from gturtle import *
makeTurtle()
hideTurtle()

def flower():
    clear("cornsilk")

    setPenColor("mediumturquoise")
    setFillColor("mediumturquoise")
    startPath()
    repeat 6:
        startPath()
        repeat 2:
            repeat 18:
                forward(5)
                right(5)
            right(90)
        right(60)
    fillPath()
    setPenColor("cornsilk")
    dot(30)


while True:
    flower()
    delay(20)
    clear("cornsilk")
    right(1)
```
![](images/Turning%20Flower.mp4)

### Checkerboard ⭐⭐
Draw a checkerboard with 8 × 8 squares in black and white.

**Tips:**

- Write a function `square(x, y, color)` that draws one filled square of 50 pixels.
- Use two variables, `row` and `column`, and two `repeat 8:` loops inside each other.
- A square is black when `row + column` is even. Check it with `if (row + column) % 2 == 0:` (remember `%` from Lesson 5).
- The position of a square is `x = -200 + column * 50` and `y = -200 + row * 50`.
- Draw a border around the board at the end.

```solution
from gturtle import *
makeTurtle()
hideTurtle()

def square(x, y, color):
    penUp()
    setPos(x, y)
    setFillColor(color)
    startPath()
    repeat 4:
        forward(50)
        right(90)
    fillPath()

row = 0
repeat 8:
    column = 0
    repeat 8:
        x = -200 + column * 50
        y = -200 + row * 50
        if (row + column) % 2 == 0:
            square(x, y, "black")
        else:
            square(x, y, "white")
        column = column + 1
    row = row + 1

# border
setPos(-200, -200)
penDown()
repeat 4:
    forward(400)
    right(90)
```
![](images/ex-checkerboard.png)

### Drawing with the Keyboard ⭐⭐
Make a small drawing program. The arrow keys move the turtle, and the keys R, G and B change the color.

**Tips:**

- Use `while True:` and `k = getKeyCode()` like in Lesson 10.
- Arrow up (38) goes `forward(20)`, arrow left (37) turns `left(90)`, arrow right (39) turns `right(90)`.
- The letter keys have these codes: R = 82, G = 71, B = 66.
- Use `if` and `elif` (Lesson 7), so only one thing happens for each key.
- Click on the drawing area once before you press keys.

```solution
from gturtle import *
makeTurtle()
setPenWidth(3)

while True:
    k = getKeyCode()
    if k == 38:
        forward(20)
    elif k == 37:
        left(90)
    elif k == 39:
        right(90)
    elif k == 82:
        setPenColor("red")
    elif k == 71:
        setPenColor("green")
    elif k == 66:
        setPenColor("blue")
    delay(20)
```
![](images/ex-keyboard-drawing.png)

### Daisy ⭐⭐
Draw a daisy with 12 white petals and a yellow centre on a light green background. Use `repeat` three times, one inside the other.

**Tips:**

- Paint the background with `clean("lightgreen")`.
- One petal is like a leaf of the Turning Flower: `repeat 2:` with an inner `repeat 18:` (`forward(7)` and `right(5)`), then `right(90)`.
- Fill each petal white with `setFillColor("white")`, `startPath()` and `fillPath()`.
- Put the petal into `repeat 12:` and turn `right(30)` after each petal (12 × 30 = 360).
- At the end, make a yellow `dot(70)` in the middle.

```solution
from gturtle import *
makeTurtle()
hideTurtle()
clean("lightgreen")

setFillColor("white")
repeat 12:
    startPath()
    repeat 2:
        repeat 18:
            forward(7)
            right(5)
        right(90)
    fillPath()
    right(30)

setPenColor("yellow")
dot(70)
```
![](images/ex-daisy.png)

### Soccer Field ⭐⭐
Draw a soccer field with all the white lines: the border, the middle line, the centre circle, the penalty areas, the goal areas, the penalty spots and the arcs.

**Tips:**

- Paint the grass with `clean("lightgreen")`, and make thick white lines with `setPenColor("white")` and `setPenWidth(3)`.
- Write a function `rectangle(x, y, w, h)` for the border, the penalty areas and the goal areas. After a rectangle or a circle the turtle looks up again, because it turned 360 degrees.
- Careful: `setPos()` jumps without drawing. Use `penUp()` and `setPos()` to go to the start, then `penDown()` and `forward()` to draw.
- A circle with radius 50 is `repeat 72:` with `forward(2 * 3.14 * 50 / 72)` and `right(5)`.
- The spots are `dot(8)`.
- The arcs in front of the penalty areas are parts of a circle: start at (-200, 46), turn `right(113)` and draw `repeat 27:` with `forward(4.4)` and `right(5)`. Then turn `left(248)` to look up again.
- On the right side start at (200, 46), turn `left(113)` and draw the arc with `left(5)`.

```solution
from gturtle import *
makeTurtle()
hideTurtle()
clean("lightgreen")
setPenColor("white")
setPenWidth(3)

def rectangle(x, y, w, h):
    penUp()
    setPos(x, y)
    penDown()
    repeat 2:
        forward(h)
        right(90)
        forward(w)
        right(90)

def circle(x, y, r):
    penUp()
    setPos(x - r, y)
    penDown()
    repeat 72:
        forward(2 * 3.14 * r / 72)
        right(5)

def spot(x, y):
    penUp()
    setPos(x, y)
    dot(8)

# the field and the middle line
rectangle(-280, -160, 560, 320)
penUp()
setPos(0, -160)
penDown()
forward(320)

# centre circle and centre spot
circle(0, 0, 50)
spot(0, 0)

# penalty areas, goal areas and penalty spots
rectangle(-280, -110, 80, 220)
rectangle(200, -110, 80, 220)
rectangle(-280, -45, 30, 90)
rectangle(250, -45, 30, 90)
spot(-220, 0)
spot(220, 0)

# the arcs in front of the penalty areas
penUp()
setPos(-200, 46)
right(113)
penDown()
repeat 27:
    forward(4.4)
    right(5)
left(248)          # look up again

penUp()
setPos(200, 46)
left(113)
penDown()
repeat 27:
    forward(4.4)
    left(5)
```
![](images/ex-soccer-field.png)
