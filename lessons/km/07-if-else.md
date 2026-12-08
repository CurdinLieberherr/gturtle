# មេរៀនទី ៧៖ លក្ខខណ្ឌ if / else

ដោយប្រើលក្ខខណ្ឌ if-else អ្នកអាចសួរសំណួរទៅកូដបាន។

```python
a = 10
b = 5

if a > b:
    print("a is bigger")
else:
    print("b is bigger")
```
```output
a is bigger
```

អ្នកក៏អាចមានលក្ខខណ្ឌច្រើន ដោយប្រើ `elif`។

```python
color = "red"

if color == "green":
    print("Go!")
elif color == "yellow":
    print("Careful!")
else:
    print("Stop!")
```
```output
Stop!
```

ឥឡូវយើងអាចប្រើវាជាមួយអណ្តើក។ ដោយប្រើ `getX()` និង `getY()` អ្នកដឹងទីតាំងបច្ចុប្បន្នរបស់អណ្តើក ក្នុងប្រព័ន្ធកូអរដោនេ។ `while True:` គឺដូចជាការធ្វើម្តងទៀត (repeat) ដែលដំណើរការជារៀងរហូត។ អណ្តើកមិនដែលចេញក្រៅប្រអប់ឡើយ។

```python
from gturtle import *
makeTurtle()

while True:
    x = getX()
    y = getY()
    print(x,y)
    if y > 200:
        right(130)
        forward(10)
    elif x > 300:
        right(95)
        forward(10)
    elif y < -200:
        right(130)
        forward(10)
    elif x < -300:
        right(130)
        forward(10)
    else:
        forward(5)
```
![](images/image24.png)
