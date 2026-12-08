# មេរៀនទី ៩៖ គំនូរមានចលនា (Animation)

អ្នកអាចធ្វើឱ្យរាងមួយមានចលនា ដោយគូរវា លុបវា ហើយគូរវាម្តងទៀត។ បើធ្វើដូចនេះក្នុងរង្វិលជុំ (loop) អ្នកនឹងបានជាខ្សែភាពយន្តមួយ។ អនុគមន៍ `clear()` លុបគំនូរចោល ហើយ `delay(100)` ផ្អាកបន្តិច ដើម្បីកុំឱ្យលឿនពេក។ ត្រូវប្រើ `hideTurtle()` ផងដែរ ដើម្បីលាក់អណ្តើក ហើយឱ្យគំនូរបង្ហាញភ្លាមៗ។

```python
from gturtle import *
makeTurtle()
hideTurtle()

def ball(x,y):
    setPos(x,y)
    setPenColor("blue")
    setFillColor("blue")
    startPath()
    repeat 72:
        forward(2)
        right(5)
    fillPath()

x = 0
while True:
    ball(x,0)
    delay(100)
    x = x + 5
    clear()
```
![បាល់ពណ៌ខៀវរំកិលទៅខាងស្តាំ។](images/image28.png)
