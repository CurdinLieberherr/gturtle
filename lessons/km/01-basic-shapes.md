# មេរៀនទី ១៖ រាងធរណីមាត្រមូលដ្ឋាន

ដោយប្រើ `forward()`, `right()` និង `left()` អ្នកអាចគូររាងផ្សេងៗបាន។ ពាក្យបញ្ជា `forward()` គូរបន្ទាត់ទៅតាមលេខដែលអ្នកដាក់៖ `forward(100)` គូរបន្ទាត់វែង 100 ភីកសែល ចំណែក `forward(10)` គូរបន្ទាត់ខ្លីជាង គឺវែងតែ 10 ភីកសែលប៉ុណ្ណោះ។ ពាក្យបញ្ជា `right()` អនុញ្ញាតឱ្យអ្នកបង្វិលទិសដៅរបស់អណ្តើកជាដឺក្រេ។ `right(90)` បង្វិលអណ្តើក 90 ដឺក្រេ ហើយ `right(180)` បង្វិលវា 180 ដឺក្រេ។

### ឧទាហរណ៍

```python
from gturtle import *
makeTurtle()

forward(50)
right(90)
forward(50)
right(90)
forward(50)
right(90)
forward(50)
```
![](images/image1.png)

```python
from gturtle import *
makeTurtle()

right(30)
forward(100)
right(120)
forward(100)
right(120)
forward(100)
```
![](images/image2.png)

```python
from gturtle import *
makeTurtle()

forward(50)
right(90)
forward(50)
right(90)
forward(50)
left(90)
forward(50)
right(90)
forward(50)
right(90)
forward(50)
left(90)
forward(50)
right(90)
forward(50)
right(90)
forward(50)
left(90)
forward(50)
right(90)
forward(50)
right(90)
forward(50)
left(90)
```
![](images/image3.png)

ធរណីមាត្រនៃត្រីកោណ អាចពន្យល់បានដោយក្រាហ្វខាងក្រោម។

![អណ្តើកចាប់ផ្តើមដោយបែរមុខឡើងលើ។ right(30) បង្កើតមុំ 60° នៅចំណុចចាប់ផ្តើម ហើយ right(120) នីមួយៗ បន្សល់មុំ 60° នៅខាងក្នុងត្រីកោណ។](images/image4.png)
