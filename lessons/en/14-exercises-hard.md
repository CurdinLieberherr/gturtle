# Exercises: Hard ⭐⭐⭐

The hardest exercises. The ones with ⭐⭐⭐⭐ are very hard.

### Bouncing Turning Flower ⭐⭐⭐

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

### Cambodian Flag ⭐⭐⭐⭐

Draw the flag of Cambodia: a blue, a red and a blue stripe, with Angkor Wat in white in the middle.

**Tips:**

- Write a function `rectangle(x, y, w, h, color)` for filled rectangles. You need it for the three stripes and for the temple.
- The flag is 450 wide and 300 high. The red stripe in the middle is twice as high as each blue stripe.
- Build the temple from a white rectangle with three thin steps below it, each a little wider.
- For the towers, write a function `tower(x, y, size)` that fills a pointed triangle. The middle tower is the biggest.
- A pointed tower: start at the bottom left corner, turn `right(20)`, go `forward(size)` to the top, turn `right(140)` and go `forward(size)` down again. `fillPath()` closes the bottom side by itself.
- After a tower turn `left(160)`, so the turtle looks up again for the next tower.

```solution
from gturtle import *
makeTurtle()
hideTurtle()
penUp()

def rectangle(x, y, w, h, color):
    setPos(x, y)
    setFillColor(color)
    startPath()
    repeat 2:
        forward(h)
        right(90)
        forward(w)
        right(90)
    fillPath()

def tower(x, y, size):
    setPos(x - size * 0.34, y)    # bottom left corner
    setFillColor("white")
    startPath()
    right(20)
    forward(size)                 # up to the top
    right(140)
    forward(size)                 # down to the bottom right corner
    fillPath()
    left(160)                     # look up again

# the three stripes
rectangle(-225, 75, 450, 75, "blue")
rectangle(-225, -75, 450, 150, "red")
rectangle(-225, -150, 450, 75, "blue")

# Angkor Wat
rectangle(-77, -50, 154, 50, "white")    # main building
rectangle(-81, -57, 162, 7, "white")     # three steps
rectangle(-85, -64, 170, 7, "white")
rectangle(-89, -71, 178, 7, "white")
tower(0, 0, 64)                           # middle tower
tower(-57, 0, 43)                         # left tower
tower(57, 0, 43)                          # right tower
```
![](images/ex-cambodian-flag.png)

### Pong for Two Players ⭐⭐⭐⭐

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
