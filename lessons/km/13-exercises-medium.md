# លំហាត់៖ មធ្យម ⭐⭐

លំហាត់ទាំងនេះត្រូវការជំហានច្រើនជាង៖ អនុគមន៍ អថេរ និងការរៀបចំផែនការល្អមុនពេលចាប់ផ្តើម។

### ព្រះអាទិត្យ ⭐⭐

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

### ផ្កាយភ្លឺ ⭐⭐

គូរផ្កាយពណ៌លឿងបួន ដែលផ្កាយនីមួយៗមានបួនជ្រុង និងមានទំហំខុសៗគ្នា។

**គន្លឹះ៖**

- សរសេរអនុគមន៍ `star(x, y, size)` ដើម្បីឱ្យអ្នកអាចគូរផ្កាយទាំងបួនដោយកូដដដែល។
- ចាប់ផ្តើមពីចុងខាងលើ ហើយបង្វិល `right(170)`។ បន្ទាប់មក ដើរជុំវិញផ្កាយ៖ `repeat 4:` ជាមួយ `forward(size)`, `left(70)`, `forward(size)`, `right(160)`។
- នៅចុងក្រោយ បង្វិលត្រឡប់ដោយ `left(170)` ដើម្បីឱ្យអណ្តើកមើលឡើងលើម្តងទៀត សម្រាប់ផ្កាយបន្ទាប់។
- ចាក់ពណ៌លឿងលើផ្កាយ ហើយប្រើ `penUp()` ដើម្បីកុំឱ្យមានស៊ុម។
- បន្ទាប់មក ហៅអនុគមន៍បួនដង ឧទាហរណ៍ `star(0, -40, 110)` សម្រាប់ផ្កាយធំ។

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

### ផ្ទះគូរដោយបន្ទាត់តែមួយ ⭐⭐

គូរផ្ទះនេះក្នុងពេលតែមួយ៖ ដោយមិនលើកប៊ិច និងមិនគូរបន្ទាត់ណាមួយពីរដង។

**គន្លឹះ៖**

- គិតផ្លូវនៅលើក្រដាសសិន៖ ចាប់ផ្តើមពីជ្រុងខាងក្រោមឆ្វេង ហើយបញ្ចប់នៅជ្រុងខាងក្រោមស្តាំ។
- ជញ្ជាំងវែង 100។ បន្ទាត់ទ្រេតក្នុងការ៉េវែងជាងនេះ៖ `forward(141.4)`។
- សម្រាប់បន្ទាត់ទ្រេត ត្រូវបង្វិល 135 ដឺក្រេ ឧទាហរណ៍ `right(135)`។
- ដំបូលជាត្រីកោណដែលមានជ្រុងវែង 100៖ បង្វិល `right(75)` ដើម្បីចាប់ផ្តើម ហើយ `right(120)` នៅកំពូល។
- ប្រើ `setPenColor("blue")`។

```solution
from gturtle import *
makeTurtle()
hideTurtle()
setPenColor("blue")
penUp()
setPos(-50, -100)
penDown()

forward(100)      # left wall
right(90)
forward(100)      # top of the walls
right(135)
forward(141.4)    # diagonal down to the left
left(135)
forward(100)      # floor
left(135)
forward(141.4)    # diagonal up to the left
right(75)
forward(100)      # roof, left side
right(120)
forward(100)      # roof, right side
right(30)
forward(100)      # right wall
```
![](images/ex-house-one-line.png)

### ផ្កាវិល ⭐⭐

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

### ក្តារអុក ⭐⭐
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

### គូររូបដោយប្រើក្តារចុច ⭐⭐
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

### ផ្កាដេហ្ស៊ី ⭐⭐
គូរផ្កាដេហ្ស៊ី (Daisy) ដែលមានត្របកផ្កាពណ៌ស 12 និងស្នូលពណ៌លឿង លើផ្ទៃខាងក្រោយពណ៌បៃតងខ្ចី។ ប្រើ `repeat` បីដង មួយនៅក្នុងមួយទៀត។

**គន្លឹះ៖**

- លាបពណ៌ផ្ទៃខាងក្រោយដោយ `clean("lightgreen")`។
- ត្របកផ្កាមួយគឺដូចស្លឹកនៃផ្កាវិល៖ `repeat 2:` ដែលមាន `repeat 18:` នៅខាងក្នុង (`forward(7)` និង `right(5)`) បន្ទាប់មក `right(90)`។
- ចាក់ពណ៌សលើត្របកផ្កានីមួយៗដោយ `setFillColor("white")`, `startPath()` និង `fillPath()`។
- ដាក់ត្របកផ្កាទៅក្នុង `repeat 12:` ហើយបង្វិល `right(30)` ក្រោយត្របកនីមួយៗ (12 × 30 = 360)។
- នៅចុងក្រោយ គូរ `dot(70)` ពណ៌លឿងនៅកណ្តាល។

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

### ទីលានបាល់ទាត់ ⭐⭐
គូរទីលានបាល់ទាត់ដែលមានបន្ទាត់ពណ៌សទាំងអស់៖ ស៊ុម បន្ទាត់កណ្តាល រង្វង់កណ្តាល តំបន់ប៉េណាល់ទី តំបន់ទ្វារ ចំណុចប៉េណាល់ទី និងធ្នូ។

**គន្លឹះ៖**

- លាបពណ៌ស្មៅដោយ `clean("lightgreen")` ហើយធ្វើបន្ទាត់ពណ៌សក្រាស់ដោយ `setPenColor("white")` និង `setPenWidth(3)`។
- សរសេរអនុគមន៍ `rectangle(x, y, w, h)` សម្រាប់ស៊ុម តំបន់ប៉េណាល់ទី និងតំបន់ទ្វារ។ ក្រោយគូរចតុកោណកែង ឬរង្វង់ អណ្តើកមើលឡើងលើម្តងទៀត ព្រោះវាបានបង្វិល 360 ដឺក្រេ។
- ប្រយ័ត្ន៖ `setPos()` លោតទៅ ដោយមិនគូរ។ ប្រើ `penUp()` និង `setPos()` ដើម្បីទៅចំណុចចាប់ផ្តើម បន្ទាប់មក `penDown()` និង `forward()` ដើម្បីគូរ។
- រង្វង់ដែលមានកាំ 50 គឺ `repeat 72:` ជាមួយ `forward(2 * 3.14 * 50 / 72)` និង `right(5)`។
- ចំណុចគឺ `dot(8)`។
- ធ្នូនៅមុខតំបន់ប៉េណាល់ទីជាផ្នែកនៃរង្វង់៖ ចាប់ផ្តើមនៅ (-200, 46) បង្វិល `right(113)` ហើយគូរ `repeat 27:` ជាមួយ `forward(4.4)` និង `right(5)`។ បន្ទាប់មក បង្វិល `left(248)` ដើម្បីមើលឡើងលើម្តងទៀត។
- នៅខាងស្តាំ ចាប់ផ្តើមនៅ (200, 46) បង្វិល `left(113)` ហើយគូរធ្នូដោយ `left(5)`។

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
