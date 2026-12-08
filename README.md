# gturtle 🐢

Introduction to programming with **gturtle** in [TigerJython](https://webtigerjython.ethz.ch), in English and Khmer (ភាសាខ្មែរ).

The lessons are Markdown files in `lessons/en/` and `lessons/km/`. On every push to `main`, GitHub runs `build.py` and publishes the website with GitHub Pages.

## Add or change a lesson

1. Create or edit a file in `lessons/en/`, for example `12-stars.md`. The number sets the order.
2. Put the Khmer version with the **same file name** in `lessons/km/`. If it is missing, the English text is shown on the Khmer page.
3. Put pictures in `images/`.
4. Commit and push. The website updates after about a minute.

### How to write a lesson

````markdown
# Lesson 12: Stars

Normal text. Use `forward()` for commands and **bold** for important words.

```python
from gturtle import *
makeTurtle()

repeat 5:
    forward(100)
    right(144)
```
![Optional caption under the picture](images/star.png)
````

- A `python` code block followed by a picture → code on the left, picture on the right.
- A `python` code block followed by an `output` block → code on the left, console result on the right.
- A code block on its own → just the code.
- A `solution` code block (instead of `python`) → the code is hidden behind a **Show solution** button. Use it for exercises.
- The picture can also be a video: `![](images/name.mp4)`. It plays by itself in a loop. Use `.mp4` so it works in every browser, and write spaces in file names as `%20`, e.g. `images/Turning%20Flower.mp4`.
- A picture on its own → full-width picture, the text in `[ ]` becomes the caption.
- `### Heading` for a smaller heading inside a lesson, and normal Markdown tables work too.

## Preview on your computer

```bash
pip3 install markdown
python3 build.py
open _site/index.html
```
