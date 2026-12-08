# មេរៀនទី ២៖ ពាក្យបញ្ជាធ្វើម្តងទៀត (repeat)

ដោយប្រើពាក្យបញ្ជា `repeat` អ្នកអាចប្រាប់កម្មវិធីឱ្យធ្វើផ្នែកដែលចូលបន្ទាត់ (indent) ខាងក្រោមវាម្តងហើយម្តងទៀត។ ខាងក្រោមនេះជាឧទាហរណ៍រាងដដែល ប៉ុន្តែសរសេរដោយប្រើពាក្យបញ្ជា repeat។

```python
from gturtle import *
makeTurtle()

repeat 4:
    forward(50)
    right(90)
```
![](images/image1.png)

```python
from gturtle import *
makeTurtle()

right(30)
repeat 3:
    forward(50)
    right(120)
```
![](images/image2.png)

```python
from gturtle import *
makeTurtle()

repeat 4:
    forward(50)
    right(90)
    forward(50)
    right(90)
    forward(50)
    left(90)
```
![](images/image3.png)

```python
from gturtle import *
makeTurtle()

repeat 4:
    repeat 2:
        forward(50)
        right(90)
    forward(50)
    left(90)
```
![](images/image5.png)

```python
from gturtle import *
makeTurtle()

repeat 6:
    forward(50)
    right(60)
```
![](images/image6.png)

```python
from gturtle import *
makeTurtle()

repeat 8:
    forward(50)
    right(45)
```
![](images/image7.png)

![សម្រាប់រាងប្រាំបីជ្រុង ការបង្វិលម្តងៗ = 360° ÷ 8 = 45°។ ក្រោយបង្វិល 8 ដង អណ្តើកបានបង្វិលសរុប 360° គឺមួយជុំពេញ។](images/image8.png)

```python
from gturtle import *
makeTurtle()

repeat 20:
    forward(50)
    right(18)
```
![](images/image9.png)

```python
from gturtle import *
makeTurtle()

repeat 72:
    forward(5)
    right(5)
```
![360 / 72 = 5](images/image10.png)

### លំហាត់រាងកម្រិតខ្ពស់

```python
from gturtle import *
makeTurtle()
speed(-1)

#each repeat makes one full leaf
repeat 6:
    #repeat bow 2 times to get a leaf
    repeat 2:
        #this makes one bow
        repeat 18:
            forward(5)
            right(5)
        right(90)
    #this defines the direction
    #of the following leaf
    right(60)
```
![](images/image11.png)

```python
from gturtle import *
makeTurtle()
speed(-1)

#each repeat makes one full leaf
repeat 18:
    #repeat bow 2 times to get a leaf
    repeat 2:
        #this makes one bow
        repeat 18:
            forward(5)
            right(5)
        right(90)
    #this defines the direction
    #of the following leaf
    right(20)
```
![](images/image12.png)

តើអ្នកឃើញទេថា ចំនួនស្លឹក គុណនឹងមុំចុងក្រោយ តែងតែស្មើ 360 ដើម្បីបានផ្កាមួយពេញ? អ្នកអាចបង្កើនចំនួនស្លឹកបានតាមចិត្ត។ ចំនួនអតិបរមាគឺ 360 ហើយពេលនោះមុំចុងក្រោយនឹងស្មើ 1 ដឺក្រេ។
