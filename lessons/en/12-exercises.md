# Exercises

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
