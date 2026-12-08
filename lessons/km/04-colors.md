# មេរៀនទី ៤៖ ពណ៌

អ្នកអាចគូរជាពណ៌ ដោយប្តូរពណ៌ប៊ិចជាមួយពាក្យបញ្ជា `setPenColor()`។

```python
from gturtle import *
makeTurtle()

setPenColor("red")
forward(100)
right(90)
setPenColor("blue")
forward(100)
right(90)
setPenColor("yellow")
forward(100)
right(90)
setPenColor("green")
forward(100)
```
![](images/image15.png)

អ្នកក៏អាចសម្រេចមិនគូរបន្ទាត់ ដោយប្រើ `penUp()` (លើកប៊ិច) ហើយគូរបន្ទាត់ម្តងទៀតដោយប្រើ `penDown()` (ដាក់ប៊ិចចុះ)។

```python
from gturtle import *
makeTurtle()


repeat 5:
    forward(10)
    penUp()
    forward(10)
    penDown()
```
![](images/image16.png)

អ្នកក៏អាចគូរចំណុចមូលៗ ដោយប្រើពាក្យបញ្ជា `dot()`។ ប្រើវារួមជាមួយ `penUp()` ដើម្បីគូរតែចំណុចប៉ុណ្ណោះ។

```python
from gturtle import *
makeTurtle()
penUp()
setPenColor("red")
forward(100)
dot(40)
right(90)
setPenColor("blue")
forward(100)
dot(40)
right(90)
setPenColor("yellow")
forward(100)
dot(40)
right(90)
setPenColor("green")
forward(100)
dot(40)
right(90)
```
![](images/image17.png)

ដោយប្រើ `setFillColor("green")`, `startPath()` និង `fillPath()` អ្នកអាចចាក់ពណ៌ពេញក្នុងរាងណាមួយក៏បាន។

```python
from gturtle import *
makeTurtle()

setFillColor("yellow")
startPath()
repeat 5:
    forward(100)
    right(145)
fillPath()
```
![](images/image18.png)

ជាមួយ `penUp()` បន្ទាត់ជុំវិញរាងនឹងមើលមិនឃើញ។ អ្នកក៏អាចគូររាងច្រើនក្នុងពណ៌ខុសៗគ្នាបានដែរ។

```python
from gturtle import *
makeTurtle()
penUp()
setFillColor("yellow")
startPath()
repeat 5:
    forward(50)
    right(145)
fillPath()
setPos(100,100)
setFillColor("darkcyan")
startPath()
repeat 4:
    forward(50)
    right(90)
fillPath()
```
![](images/image19.png)

អ្នកថែមទាំងអាចគូរដើមត្នោតបានទៀតផង៖

```python
from gturtle import *
makeTurtle()

setFillColor("saddlebrown")
startPath()
repeat 2:
    forward(100)
    right(90)
    forward(20)
    right(90)
fillPath()

forward(100)
right(90)
forward(10)
left(180)

setFillColor("green")
repeat 6:
    startPath()
    repeat 2:
        repeat 10:
            forward(12)
            right(4)
        right(140)
    fillPath()
    right(30)
```
![](images/image20.png)

អ្នកអាចលុបផ្ទៃគូរទាំងមូលដោយប្រើពាក្យបញ្ជា `clean()` ឬចាក់ពណ៌ផ្ទៃខាងក្រោយ ឧទាហរណ៍ `clean("red")`។ បន្ទាប់មក អ្នកអាចគូរទង់ជាតិស្វីស ដោយប្រើកូដខាងក្រោម។

```python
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
![](images/image21.png)

![ឈ្មោះពណ៌ទាំងអស់ ដែលអ្នកអាចប្រើជាមួយ gturtle។](images/image22.png)
