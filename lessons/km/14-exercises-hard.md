# លំហាត់៖ ពិបាក ⭐⭐⭐

លំហាត់ពិបាកបំផុត។ លំហាត់ដែលមាន ⭐⭐⭐⭐ គឺពិបាកណាស់។

### ផ្កាវិលលោតខ្ទាត ⭐⭐⭐

ធ្វើឱ្យផ្កាវិលផ្លាស់ទីលើអេក្រង់ ហើយលោតខ្ទាតត្រឡប់ពីគែម ដូចបាល់មួយ។

**គន្លឹះ៖**

- ផ្តល់អថេរពីរដល់អនុគមន៍ `flower(x,y)` ហើយចាប់ផ្តើមវាដោយ `setPos(x,y)`។
- រក្សាទុកទីតាំងក្នុង `x` និង `y` ហើយល្បឿនក្នុង `stepx` និង `stepy`។
- ក្នុងរង្វិលជុំនីមួយៗ បូកល្បឿនទៅទីតាំង៖ `x = x + stepx`។
- នៅពេលផ្កាដល់គែម ត្រូវប្តូរទិសដៅទៅវិញដោយ `stepx = stepx * -1`។ ប្រើ `if` និង `or` ដើម្បីពិនិត្យគែមទាំងសងខាង។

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

### ទង់ជាតិកម្ពុជា ⭐⭐⭐⭐

គូរទង់ជាតិកម្ពុជា៖ ឆ្នូតពណ៌ខៀវ ក្រហម និងខៀវ ដែលមានប្រាសាទអង្គរវត្តពណ៌សនៅកណ្តាល។

**គន្លឹះ៖**

- សរសេរអនុគមន៍ `rectangle(x, y, w, h, color)` សម្រាប់ចតុកោណកែងចាក់ពណ៌ពេញ។ អ្នកត្រូវការវាសម្រាប់ឆ្នូតទាំងបី និងសម្រាប់ប្រាសាទ។
- ទង់ជាតិមានទទឹង 450 និងកម្ពស់ 300។ ឆ្នូតក្រហមនៅកណ្តាលមានកម្ពស់ពីរដងនៃឆ្នូតខៀវនីមួយៗ។
- សង់ប្រាសាទពីចតុកោណកែងពណ៌សមួយ ដែលមានកាំជណ្តើរស្តើងបីនៅខាងក្រោម ហើយកាំនីមួយៗធំជាងមុនបន្តិច។
- សម្រាប់កំពូលប្រាសាទ សរសេរអនុគមន៍ `tower(x, y, size)` ដែលចាក់ពណ៌ពេញក្នុងត្រីកោណស្រួចមួយ។ កំពូលកណ្តាលធំជាងគេ។
- កំពូលស្រួចមួយ៖ ចាប់ផ្តើមនៅជ្រុងខាងក្រោមឆ្វេង បង្វិល `right(20)` ទៅ `forward(size)` ដល់កំពូល បង្វិល `right(140)` ហើយទៅ `forward(size)` ចុះមកវិញ។ `fillPath()` បិទផ្នែកខាងក្រោមដោយខ្លួនវាផ្ទាល់។
- ក្រោយកំពូលនីមួយៗ បង្វិល `left(160)` ដើម្បីឱ្យអណ្តើកមើលឡើងលើម្តងទៀត សម្រាប់កំពូលបន្ទាប់។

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

### ហ្គេម Pong សម្រាប់អ្នកលេងពីរនាក់ ⭐⭐⭐⭐

សរសេរកម្មវិធីហ្គេមល្បី Pong។ បាល់មួយហោះឆ្លងកាត់អេក្រង់ ហើយលោតខ្ទាតពីខាងលើ និងខាងក្រោម។ អ្នកលេងម្នាក់ៗមានរនាំងមួយ ហើយព្យាយាមវាយបាល់ត្រឡប់ទៅវិញ។ បើអ្នកលេងម្នាក់វាយបាល់មិនត្រូវ អ្នកលេងម្នាក់ទៀតទទួលបានមួយពិន្ទុ។

- អ្នកលេងខាងឆ្វេង៖ **W** (ឡើងលើ) និង **S** (ចុះក្រោម)
- អ្នកលេងខាងស្តាំ៖ **↑** (ឡើងលើ) និង **↓** (ចុះក្រោម)

**គន្លឹះ៖**

- បង្កើតវាដូចគំនូរមានចលនាក្នុងមេរៀនទី ៩៖ ក្នុងរង្វិលជុំ `while True:` គណនាទីតាំងថ្មី បន្ទាប់មក `clear("black")` ហើយគូរអ្វីៗទាំងអស់ម្តងទៀត។ បញ្ចប់រង្វិលជុំដោយ `delay(20)`។
- សរសេរអនុគមន៍បី៖ `paddle(x, y)` សម្រាប់ចតុកោណកែងពណ៌ស `ball(x, y)` សម្រាប់ `dot(20)` ពណ៌លឿង និង `score(left, right)` សម្រាប់ពិន្ទុ។
- ប្រើអថេរសម្រាប់អ្វីៗដែលផ្លាស់ប្តូរ៖ `leftY` និង `rightY` សម្រាប់រនាំង `x` និង `y` សម្រាប់បាល់ `stepx` និង `stepy` សម្រាប់ល្បឿនរបស់វា និង `leftPoints` និង `rightPoints`។
- អានក្តារចុចដោយ `k = getKeyCode()`។ លេខកូដប៊ូតុងគឺ W = 87, S = 83, ↑ = 38 និង ↓ = 40។ ផ្លាស់ទីរនាំង 30 សម្រាប់ការចុចម្តងៗ ហើយឈប់វានៅគែម៖ `if k == 87 and leftY < 200:`។
- បាល់លោតខ្ទាតពីខាងលើ និងខាងក្រោម ដូចផ្កាវិលលោតខ្ទាត៖ `stepy = stepy * -1`។
- បាល់ប៉ះរនាំងខាងឆ្វេង នៅពេល `x` នៅចន្លោះ -280 និង -255 ហើយ `y` នៅចន្លោះ `leftY - 50` និង `leftY + 50`។ ភ្ជាប់ការពិនិត្យទាំងអស់នេះដោយ `and`។ ពិនិត្យ `stepx < 0` ផងដែរ ដើម្បីឱ្យបាល់លោតខ្ទាតតែនៅពេលវាហោះទៅរករនាំងប៉ុណ្ណោះ។
- នៅពេលបាល់ហួសរនាំង (`x < -300` ឬ `x > 300`) ឱ្យមួយពិន្ទុដល់អ្នកលេងម្នាក់ទៀត ដាក់បាល់ត្រឡប់មកកណ្តាលវិញ ហើយប្តូរទិសដៅរបស់វាដោយ `stepx = stepx * -1`។
- សរសេរពិន្ទុដោយ `setFontSize(30)` និង `label(str(left) + "  :  " + str(right))`។
- ចុចលើផ្ទៃហ្គេមម្តងសិន មុនពេលលេង ហើយ**ចុចប៊ូតុងម្តងៗ**។ កុំសង្កត់ជាប់ បើមិនដូច្នោះទេ ប៊ូតុងរបស់អ្នកលេងម្នាក់ទៀតនឹងបាត់។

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
