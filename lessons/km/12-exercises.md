# លំហាត់

សូមសាកល្បងធ្វើលំហាត់នីមួយៗដោយខ្លួនឯងសិន។ បើកចម្លើយតែនៅពេលអ្នកជាប់គាំង ឬដើម្បីប្រៀបធៀបជាមួយកូដរបស់អ្នក។

⭐ ងាយស្រួល · ⭐⭐ មធ្យម · ⭐⭐⭐ ពិបាក · ⭐⭐⭐⭐ ពិបាកណាស់

### ជណ្តើរ ⭐

**កម្រិតលំបាក៖ ងាយស្រួល**

គូរជណ្តើរដែលមាន 5 កាំ ឡើងទៅខាងស្តាំ។

**គន្លឹះ៖**

- កាំជណ្តើរមួយគឺ៖ ឡើងលើ បង្វិលស្តាំ ទៅមុខ បង្វិលឆ្វេង។
- ប្រើ `repeat 5:` ដើម្បីឱ្យអ្នកសរសេរតែកាំមួយប៉ុណ្ណោះ។
- ធ្វើឱ្យបន្ទាត់នីមួយៗវែង 50 ភីកសែល។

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

### វង់ការ៉េ ⭐

**កម្រិតលំបាក៖ ងាយស្រួល**

គូររាងវង់ដែលធ្វើពីបន្ទាត់ត្រង់។ បន្ទាត់នីមួយៗវែងជាងបន្ទាត់មុនបន្តិច។

**គន្លឹះ៖**

- រក្សាទុកប្រវែងបន្ទាត់ក្នុងអថេរមួយ៖ `size = 5`។
- ក្រោយបន្ទាត់នីមួយៗ បង្វិល `right(90)` ហើយធ្វើឱ្យបន្ទាត់វែងជាងមុន៖ `size = size + 6`។
- ធ្វើបែបនេះម្តងហើយម្តងទៀត 50 ដង។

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

### តារាងមេគុណ ⭐

**កម្រិតលំបាក៖ ងាយស្រួល**

បង្ហាញតារាងមេគុណ 7 ក្នុងកុងសូល (console)៖ 7 x 1 = 7, 7 x 2 = 14, … រហូតដល់ 7 x 10 = 70។

**គន្លឹះ៖**

- ប្រើអថេរ `i` ដែលចាប់ផ្តើមពី 1 ហើយកើនឡើង 1 រាល់ពេល repeat។
- គណនាលទ្ធផលដោយ `number * i`។
- ដើម្បីបង្ហាញអក្សរ និងលេខជាមួយគ្នា ត្រូវប្តូរលេខទៅជាអក្សរដោយ `str()`៖ `print(str(number) + " x " + str(i))`។
- ប្តូរ `number = 7` ដើម្បីបង្ហាញតារាងមេគុណផ្សេងទៀត។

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

### ភ្លើងចរាចរណ៍ ⭐

**កម្រិតលំបាក៖ ងាយស្រួល**

គូរភ្លើងចរាចរណ៍៖ ប្រអប់ពណ៌ខ្មៅ ដែលមានភ្លើងពណ៌ក្រហម លឿង និងបៃតង។

**គន្លឹះ៖**

- គូរប្រអប់ដោយប្រើ `setFillColor("black")`, `startPath()` និង `fillPath()`។
- ប្រើ `penUp()` មុន `setPos(x,y)` ដើម្បីកុំឱ្យអណ្តើកគូរបន្ទាត់ ពេលវាផ្លាស់ទី។
- ភ្លើងមួយគឺជាចំណុចធំមួយ៖ `setPenColor("red")` ហើយបន្ទាប់មក `dot(90)`។
- ប្រអប់ចាប់ពី y = -165 ដល់ y = 165។ ដាក់ភ្លើងនៅ y = 105, 0 និង -105។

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

### ព្រះអាទិត្យ ⭐⭐

**កម្រិតលំបាក៖ មធ្យម**

គូរព្រះអាទិត្យលើមេឃពណ៌ខៀវ៖ រង្វង់ពណ៌លឿង ដែលមានកាំរស្មីពណ៌ទឹកក្រូច 12។

**គន្លឹះ៖**

- លាបពណ៌មេឃដោយ `clear("skyblue")`។
- កាំរស្មីមួយគឺជាបន្ទាត់ទៅមុខ ហើយត្រឡប់មកវិញ៖ `forward(170)` រួច `forward(-170)`។
- កាំរស្មី 12 បំពេញរង្វង់មួយជុំ ដូច្នេះបង្វិល `right(360 / 12)` ក្រោយកាំរស្មីនីមួយៗ។
- ពាក្យបញ្ជាថ្មី៖ `setPenWidth(6)` ធ្វើឱ្យបន្ទាត់ក្រាស់ជាងមុន។
- គូរកាំរស្មីមុន ហើយគូរ `dot(200)` ពណ៌លឿងធំចុងក្រោយ ដើម្បីឱ្យវាគ្របពីលើផ្នែកកណ្តាល។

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

### ផ្ទះ ⭐⭐

**កម្រិតលំបាក៖ មធ្យម**

គូរផ្ទះមួយដែលមានដំបូល ទ្វារ និងបង្អួចពីរ។ សរសេរអនុគមន៍សម្រាប់ចតុកោណកែង ដើម្បីឱ្យអ្នកអាចប្រើវាបាន 4 ដង។

**គន្លឹះ៖**

- បង្កើតអនុគមន៍ `rectangle(x, y, w, h, color)` ដូចក្នុងមេរៀនទី ៨។
- ចាប់ផ្តើមអនុគមន៍ដោយ `penUp()` និង `setPos(x, y)`។
- ដំបូលជាត្រីកោណ៖ បង្វិល `right(30)` មុន រួច `repeat 3:` ជាមួយ `forward(200)` និង `right(120)`។ នៅចុងក្រោយ បង្វិលត្រឡប់វិញដោយ `left(30)`។
- គូរជញ្ជាំងមុន បន្ទាប់មកគូរទ្វារ និងបង្អួចពីលើវា។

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

### ជួររាងធរណីមាត្រ ⭐⭐

**កម្រិតលំបាក៖ មធ្យម**

គូររាងប្រាំមួយនៅជាប់គ្នា៖ ត្រីកោណ ការ៉េ បញ្ចកោណ ឆកោណ សត្តកោណ និងអដ្ឋកោណ (រាងប្រាំបីជ្រុង)។

**គន្លឹះ៖**

- សរសេរអនុគមន៍ `polygon(corners, size)` ដែលគូររាងមួយ។ ចូរចាំពីមេរៀនទី ៦៖ បង្វិល `right(360 / corners)`។
- ប្រើអថេរ `corners` ដែលចាប់ផ្តើមពី 3 ហើយកើនឡើង 1 ក្រោយរាងនីមួយៗ។
- ប្រើអថេរមួយទៀត `x` សម្រាប់ទីតាំង ហើយផ្លាស់ទីទៅស្តាំ 140 ភីកសែល ក្រោយរាងនីមួយៗ។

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

### នាឡិកា ⭐⭐

**កម្រិតលំបាក៖ មធ្យម**

គូរផ្ទៃនាឡិកាដែលមានចំណុច 12 សម្រាប់ម៉ោង។ ទ្រនិចបង្ហាញម៉ោង 3។

**គន្លឹះ៖**

- រង្វង់មូលគឺជាចំណុចពីរ៖ `dot(440)` ពណ៌ខ្មៅធំមួយ និង `dot(425)` ពណ៌សតូចជាងបន្តិចនៅពីលើ។
- សម្រាប់ចំណុចម៉ោង ត្រូវនៅកណ្តាល៖ ទៅ `forward(180)` គូរ `dot(20)` ត្រឡប់មកវិញដោយ `forward(-180)` ហើយបង្វិល `right(30)`។
- ប្រើ `penUp()` សម្រាប់ចំណុចម៉ោង ហើយ `penDown()` ម្តងទៀតសម្រាប់ទ្រនិច។
- ទ្រនិចនាទីចង្អុលឡើងលើ (12) ទ្រនិចម៉ោងចង្អុលទៅស្តាំ (3)។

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

### ក្តារអុក ⭐⭐⭐

**កម្រិតលំបាក៖ ពិបាក**

គូរក្តារអុកដែលមាន 8 × 8 ក្រឡា ពណ៌ខ្មៅ និងស។

**គន្លឹះ៖**

- សរសេរអនុគមន៍ `square(x, y, color)` ដែលគូរការ៉េចាក់ពណ៌ពេញមួយ ទំហំ 50 ភីកសែល។
- ប្រើអថេរពីរ `row` (ជួរដេក) និង `column` (ជួរឈរ) និង `repeat 8:` ពីរនៅក្នុងគ្នា។
- ក្រឡាមួយមានពណ៌ខ្មៅ នៅពេល `row + column` ជាចំនួនគូ។ ពិនិត្យវាដោយ `if (row + column) % 2 == 0:` (ចូរចាំ `%` ពីមេរៀនទី ៥)។
- ទីតាំងរបស់ក្រឡាមួយគឺ `x = -200 + column * 50` និង `y = -200 + row * 50`។
- គូរស៊ុមជុំវិញក្តារនៅចុងក្រោយ។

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

### គូររូបដោយប្រើក្តារចុច ⭐⭐⭐

**កម្រិតលំបាក៖ ពិបាក**

បង្កើតកម្មវិធីគូររូបតូចមួយ។ ប៊ូតុងព្រួញធ្វើឱ្យអណ្តើកផ្លាស់ទី ហើយប៊ូតុង R, G និង B ប្តូរពណ៌។

**គន្លឹះ៖**

- ប្រើ `while True:` និង `k = getKeyCode()` ដូចក្នុងមេរៀនទី ១០។
- ព្រួញឡើងលើ (38) ទៅ `forward(20)` ព្រួញឆ្វេង (37) បង្វិល `left(90)` ព្រួញស្តាំ (39) បង្វិល `right(90)`។
- ប៊ូតុងអក្សរមានលេខកូដទាំងនេះ៖ R = 82, G = 71, B = 66។
- ប្រើ `if` និង `elif` (មេរៀនទី ៧) ដើម្បីឱ្យមានតែរឿងមួយកើតឡើងសម្រាប់ប៊ូតុងនីមួយៗ។
- ចុចលើផ្ទៃគូរម្តងសិន មុនពេលអ្នកចុចប៊ូតុង។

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

### ផ្កាវិល

គូរផ្កាពណ៌ខៀវខ្ចី (turquoise) ដែលមានស្លឹក 6 លើផ្ទៃខាងក្រោយពណ៌ cornsilk ហើយធ្វើឱ្យវាវិលយឺតៗ ជារៀងរហូត។

**គន្លឹះ៖**

- ដាក់ការគូរផ្កាទៅក្នុងអនុគមន៍ `flower()`។
- ប្រើ `clear("cornsilk")` ដើម្បីលាបពណ៌ផ្ទៃខាងក្រោយ។
- គូរស្លឹកនីមួយៗដូចផ្កាក្នុងមេរៀនទី ២ ហើយចាក់ពណ៌ពេញដោយ `startPath()` និង `fillPath()`។
- ក្នុងរង្វិលជុំ `while True:`៖ គូរផ្កា រង់ចាំបន្តិចដោយ `delay(20)` លុបចោល ហើយបង្វិលដោយ `right(1)`។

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

### ផ្កាវិលលោតខ្ទាត ⭐⭐⭐

**កម្រិតលំបាក៖ ពិបាក**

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

### ហ្គេម Pong សម្រាប់អ្នកលេងពីរនាក់ ⭐⭐⭐⭐

**កម្រិតលំបាក៖ ពិបាកណាស់**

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
