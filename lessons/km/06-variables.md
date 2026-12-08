# មេរៀនទី ៦៖ អថេរ

អថេរ (variable) ប្រើសម្រាប់រក្សាទុកព័ត៌មាន។ អ្នកអាចដាក់ឈ្មោះវាតាមចិត្ត។

```python
from gturtle import *
makeTurtle()
text = "Hello World!"
print(text)
```
```output
Hello World!
```

អ្នកអាចធ្វើដូចគ្នាជាមួយលេខ ហើយធ្វើការគណនា៖

```python
from gturtle import *
makeTurtle()
a = 3
b = 2
print(a+b)
print(a*b)
print(a**b)
print(2*a+3*b)
```
```output
5, 6, 9, 12
```

អ្នកក៏អាចកែប្រែអថេរ ហើយសរសេរជាន់លើតម្លៃចាស់បាន។ ឧទាហរណ៍ខាងក្រោមផ្តល់លទ្ធផល 10។

```python
from gturtle import *
makeTurtle()
a = 3
b = 2
a = 2 * (a + b)
print(a)
```
```output
10
```

អ្នកក៏អាចប្រើ repeat បានដែរ។ កូដនេះបង្ហាញលេខនីមួយៗ ពី 1 ដល់ 10៖

```python
from gturtle import *
makeTurtle()
a = 0
repeat 10:
    a = a + 1
    print(a)
```
```output
1 2 3 4 5 6 7 8 9 10
```

### ប្រើការគណនា និងអថេរ ដើម្បីគូររាង

ចូរចាំថា៖ សម្រាប់រាងបិទជិត ដូចជាត្រីកោណ ចតុកោណកែង បញ្ចកោណ ឬរាងប្រាំបីជ្រុង អណ្តើកត្រូវបង្វិលសរុប 360 ដឺក្រេជានិច្ច ទើបរាងបិទជិតវិញ។ កូដខាងក្រោមគូររាងដែលមានចំនួនជ្រុងស្មើនឹងលេខដែលអ្នកដាក់ក្នុងអថេរ `corners`។ គ្រាន់តែប្តូរអថេរនេះ ទៅជាចំនួនជ្រុងដែលអ្នកចង់បាន។

```python
from gturtle import *
makeTurtle()
speed(-1)

#define the count of corners
corners = 5
#repeat for every corner
repeat corners:
    forward(50)
    #divide 360 with the count of corners
    right(360/corners)
```
```output
corners = 5 គូរបានរាងប្រាំជ្រុង (បញ្ចកោណ)។
```
