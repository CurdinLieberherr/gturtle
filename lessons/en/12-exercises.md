# Exercises

Try each exercise yourself first. Open the solution only when you are stuck, or to compare it with your own code.

⭐ easy · ⭐⭐ medium · ⭐⭐⭐ hard · ⭐⭐⭐⭐ very hard

### Staircase ⭐

**Difficulty: easy**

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

### Square Spiral ⭐

**Difficulty: easy**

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

### Times Table ⭐

**Difficulty: easy**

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

### Traffic Light ⭐

**Difficulty: easy**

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

### Sun ⭐⭐

**Difficulty: medium**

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

**Difficulty: medium**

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

rectangle(-100, -150, 200, 150, "khaki")      # wall
roof(-100, 0, 200, "firebrick")               # roof
rectangle(-25, -150, 50, 90, "saddlebrown")   # door
rectangle(-80, -70, 40, 40, "lightblue")      # left window
rectangle(40, -70, 40, 40, "lightblue")       # right window
```
![](images/ex-house.png)

### Row of Shapes ⭐⭐

**Difficulty: medium**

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

**Difficulty: medium**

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

### Checkerboard ⭐⭐⭐

**Difficulty: hard**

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

### Drawing with the Keyboard ⭐⭐⭐

**Difficulty: hard**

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

### Turning Flower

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

### Bouncing Turning Flower ⭐⭐⭐

**Difficulty: hard**

Make the turning flower move across the screen and bounce off the edges, like a ball.

**Tips:**

- Give the function two variables, `flower(x,y)`, and start it with `setPos(x,y)`.
- Store the position in `x` and `y`, and the speed in `stepx` and `stepy`.
- In every loop, add the speed to the position: `x = x + stepx`.
- When the flower reaches an edge, turn the direction around with `stepx = stepx * -1`. Use `if` and `or` to check both edges.

```solution
from gturtle import *
makeTurtle()
hideTurtle()

def flower(x,y):
    setPos(x,y)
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

y = 0
x = 0
stepx = 5
stepy = 5

while True:
    flower(x,y)
    delay(20)
    clear("cornsilk")
    right(1)
    x = x + stepx
    y = y + stepy
    if y > 150 or y <-150:
        stepy = stepy *-1
    if x > 300 or x <-200:
        stepx = stepx *-1
```
![](images/Bouncing%20Turning%20Flower.mp4)

### Pong for Two Players ⭐⭐⭐⭐

**Difficulty: very hard**

Program the classic game Pong. A ball flies across the screen and bounces off the top and the bottom. Each player has a paddle and tries to hit the ball back. If a player misses the ball, the other player gets a point.

- Left player: **W** (up) and **S** (down)
- Right player: **↑** (up) and **↓** (down)

**Tips:**

- Build it like the animation in Lesson 9: in a `while True:` loop, calculate the new positions, then `clear("black")` and draw everything again. End the loop with `delay(20)`.
- Write three functions: `paddle(x, y)` for a white rectangle, `ball(x, y)` for a yellow `dot(20)`, and `score(left, right)` for the points.
- Use variables for everything that changes: `leftY` and `rightY` for the paddles, `x` and `y` for the ball, `stepx` and `stepy` for its speed, and `leftPoints` and `rightPoints`.
- Read the keyboard with `k = getKeyCode()`. The key codes are W = 87, S = 83, ↑ = 38 and ↓ = 40. Move a paddle by 30 for each key press, and stop it at the edge: `if k == 87 and leftY < 200:`.
- The ball bounces off the top and bottom like the Bouncing Turning Flower: `stepy = stepy * -1`.
- The ball hits the left paddle when `x` is between -280 and -255 and `y` is between `leftY - 50` and `leftY + 50`. Combine all these checks with `and`. Also check `stepx < 0`, so the ball only bounces when it flies towards the paddle.
- When the ball goes past a paddle (`x < -300` or `x > 300`), give the other player a point, put the ball back in the middle, and change its direction with `stepx = stepx * -1`.
- Write the score with `setFontSize(30)` and `label(str(left) + "  :  " + str(right))`.
- Click on the game area once before you play, and **tap** the keys. Don't hold them down, or the other player's keys get lost.

```solution
from gturtle import *
makeTurtle()
hideTurtle()
penUp()

def paddle(x, y):
    setPos(x - 5, y - 40)
    setFillColor("white")
    startPath()
    repeat 2:
        forward(80)
        right(90)
        forward(10)
        right(90)
    fillPath()

def ball(x, y):
    setPos(x, y)
    setPenColor("yellow")
    dot(20)

def score(left, right):
    setPos(-45, 215)
    setPenColor("white")
    setFontSize(30)
    label(str(left) + "  :  " + str(right))

leftY = 0         # position of the left paddle
rightY = 0        # position of the right paddle
x = 0             # position of the ball
y = 0
stepx = 6         # speed of the ball
stepy = 4
leftPoints = 0
rightPoints = 0

while True:
    # keyboard: W / S for the left player, arrow up / down for the right player
    k = getKeyCode()
    if k == 87 and leftY < 200:
        leftY = leftY + 30
    elif k == 83 and leftY > -200:
        leftY = leftY - 30
    elif k == 38 and rightY < 200:
        rightY = rightY + 30
    elif k == 40 and rightY > -200:
        rightY = rightY - 30

    # move the ball
    x = x + stepx
    y = y + stepy

    # bounce at the top and at the bottom
    if y > 240 or y < -240:
        stepy = stepy * -1

    # bounce at the paddles
    if stepx < 0 and x < -255 and x > -280 and y > leftY - 50 and y < leftY + 50:
        stepx = stepx * -1
    if stepx > 0 and x > 255 and x < 280 and y > rightY - 50 and y < rightY + 50:
        stepx = stepx * -1

    # a player misses the ball: the other player gets a point
    if x < -300:
        rightPoints = rightPoints + 1
        x = 0
        y = 0
        stepx = stepx * -1
    if x > 300:
        leftPoints = leftPoints + 1
        x = 0
        y = 0
        stepx = stepx * -1

    # draw everything again
    clear("black")
    paddle(-270, leftY)
    paddle(270, rightY)
    ball(x, y)
    score(leftPoints, rightPoints)
    delay(20)
```
![](images/Pong.mp4)
