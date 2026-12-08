# Lesson 5: Calculations

With the `print()` command you can print anything between the brackets into the console. For example «Hello World!».

```python
from gturtle import *
makeTurtle()

print("Hello World!")
```
![](images/image23.png)

You can also do any mathematical calculation:

```python
from gturtle import *
makeTurtle()
```

| Code | Result | Meaning |
|---|---|---|
| `print( 3+2 )` | 5 | Addition |
| `print( 5-1 )` | 4 | Subtraction |
| `print( 3*2 )` | 6 | Multiplication |
| `print( 7/2 )` | 3.5 | Division |
| `print( 7//2 )` | 3 | Divide and drop the decimal |
| `print( 2**3 )` | 8 | Power: 2 × 2 × 2 = 2³ |
| `print( 8%2 )` | 0 | Remainder is 0 for an even number |
| `print( 3%2 )` | 1 | Remainder is 1 for an odd number |
| `print( 1+2*3/2-0.5 )` | 3.5 | Multiplication and division come first |
| `print( (1+2)*3/2-0.5 )` | 4 | ( ) changes the order of operations |
| `print( min(0,4,8) )` | 0 | Find the minimum |
| `print( max(0,4,8) )` | 8 | Find the maximum |
| `print( sum([0,4,8]) )` | 12 | Sum of everything in the [ ] list |
