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
