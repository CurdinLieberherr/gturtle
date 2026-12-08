# លំហាត់៖ ងាយស្រួល ⭐

សូមសាកល្បងធ្វើលំហាត់នីមួយៗដោយខ្លួនឯងសិន។ បើកចម្លើយតែនៅពេលអ្នកជាប់គាំង ឬដើម្បីប្រៀបធៀបជាមួយកូដរបស់អ្នក។

### ជណ្តើរ ⭐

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

### កង្ហារខ្យល់ ⭐

គូរកង្ហារខ្យល់នេះ ដែលមានត្រីកោណពណ៌ក្រហមបួន។ ប្រើ `repeat` ពីរដង៖ មួយនៅក្នុងមួយទៀត។

**គន្លឹះ៖**

- ត្រីកោណមួយគឺ `repeat 3:` ជាមួយ `forward(100)` និង `right(120)`។
- ចាក់ពណ៌ក្រហមដោយ `setFillColor("red")`, `startPath()` និង `fillPath()`។
- ដាក់ត្រីកោណទៅក្នុង `repeat 4:` មួយទៀត ហើយបង្វិល `right(90)` ក្រោយត្រីកោណនីមួយៗ។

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

### វង់ការ៉េ ⭐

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

### រាងបី ⭐

គូររាងទាំងបីនេះ៖ ឆកោណពណ៌លឿង កន្លះរង្វង់ពណ៌បៃតង និងត្រីកោណពណ៌ខៀវ។

**គន្លឹះ៖**

- ប្រើ `penUp()` និង `setPos(x, y)` ដើម្បីទៅរករាងនីមួយៗ ដោយមិនគូរបន្ទាត់។
- ចាក់ពណ៌រាងនីមួយៗដោយ `setFillColor(...)`, `startPath()` និង `fillPath()`។ ដោយសារប៊ិចត្រូវបានលើកឡើង រាងទាំងនោះគ្មានស៊ុមពណ៌ខ្មៅទេ។
- ឆកោណមាន 6 ជ្រុង ដូច្នេះបង្វិល `right(60)`។
- កន្លះរង្វង់គឺពាក់កណ្តាលនៃរង្វង់៖ `repeat 36:` ជាមួយ `forward(4)` និង `right(5)` បង្វិលបាន 180 ដឺក្រេ។
- ក្រោយកន្លះរង្វង់ អណ្តើកមើលចុះក្រោម។ ប្រើវាសម្រាប់ត្រីកោណដែលចង្អុលទៅខាងឆ្វេង។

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

### ទង់ជាតិស្វីស ⭐

គូរទង់ជាតិស្វីស៖ ឈើឆ្កាងពណ៌សលើផ្ទៃពណ៌ក្រហម។ ប្រើ `repeat 2` សម្រាប់របារនីមួយៗនៃឈើឆ្កាង។

**គន្លឹះ៖**

- លាបពណ៌ផ្ទៃខាងក្រោយដោយ `clean("red")`។
- ឈើឆ្កាងគឺជាចតុកោណកែងពណ៌សពីរ៖ មួយឈរ (ទទឹង 60 កម្ពស់ 200) និងមួយដេក (ទទឹង 200 កម្ពស់ 60)។
- ចតុកោណកែងមួយគឺ `repeat 2:` ជាមួយ `forward`, `right(90)`, `forward`, `right(90)`។
- ប្រើ `penUp()`, `setPos(x, y)` និង `setFillColor("white")` ជាមួយ `startPath()` និង `fillPath()`។
- របារឈរចាប់ផ្តើមនៅ (-30, -100) ហើយរបារដេកនៅ (-100, -30)។

```solution
from gturtle import *
makeTurtle()
hideTurtle()
clean("red")
penUp()
setFillColor("white")

# vertical bar
setPos(-30, -100)
startPath()
repeat 2:
    forward(200)
    right(90)
    forward(60)
    right(90)
fillPath()

# horizontal bar
setPos(-100, -30)
startPath()
repeat 2:
    forward(60)
    right(90)
    forward(200)
    right(90)
fillPath()
```
![](images/ex-swiss-cross.png)

### ភ្លើងចរាចរណ៍ ⭐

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

### តារាងមេគុណ ⭐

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
