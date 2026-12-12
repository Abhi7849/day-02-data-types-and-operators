# 🔢 Day 02 — Data Types & Operators (Python): Type & Operator Explorer

![Day](https://img.shields.io/badge/Day-2%20of%2060-blue)
![Language](https://img.shields.io/badge/Language-Python-yellow)
![Level](https://img.shields.io/badge/Level-Beginner-green)
![Licence](https://img.shields.io/badge/Licence-MIT-lightgrey)

✨ A tiny Python tool that detects the type of any value you type, shows safe conversions, and demonstrates every main operator family on your own numbers.

## 🙋 Who is this useful for?
Students and beginners who get confused between `42`, `42.0`, `"42"` and `True` — and anyone who wants a quick, hands-on refresher on Python operators before an exam or interview.

## ✨ Features
- Type any value (`42`, `3.14`, `True`, `hello`) and see its Python type: `int`, `float`, `bool` or `str`
- Shows conversions with `str()`, `int()`, `float()` and `bool()`
- Demonstrates arithmetic (`+ - * / // % **`), comparison (`== != > < >= <=`) and logical (`and or not`) operators
- Real-life example: marks percentage, pass check, and even/odd check
- Press **Enter** to accept the example values — no typing required to try it
- Friendly handling of bad input and division by zero; no libraries needed

## ▶️ How to run
```bash
python3 main.py
```
Then answer the questions in your terminal.

## 🖥️ Sample output
```text
🔢 Type & Operator Explorer
Press Enter to use the example value at any prompt.

Type any value (try 42, 3.14, True, or hello) [42]:
✅ You typed '42' -> Python type: int

🔄 Conversions of 42 (int):
   str(value)   -> '42'
   int(value)   -> 42
   float(value) -> 42.0
   bool(value)  -> True  (empty / 0 is False, anything else True)

Now two numbers for the operator demos:
First number (a) [85]: Second number (b) [100]:
🧮 Arithmetic operators with a = 85, b = 100:
   a + b  = 185      a - b  = -15
   a * b  = 8500      a / b  = 0.85
   a // b = 0  (floor division)   a % b = 85  (remainder)
   a ** b = (skipped - exponent too big, result would be huge!)

⚖️  Comparison operators (answer is True or False):
   a == b -> False    a != b -> True
   a > b  -> False    a < b  -> True
   a >= b -> False    a <= b -> True

🔗 Logical operators:
   (a > 0) and (b > 0) -> True  (both must be True)
   (a > 0) or  (b > 0) -> True  (at least one True)
   not (a == b)        -> True  (flips True/False)

🎓 Real-life example - marks percentage:
   85 / 100 * 100 = 85.00%
   Passed (>= 40%)? True
   Even score? False  (uses % remainder operator)

✨ Done! Try again with different values to see types change.
```

## 🧠 What the code does / what you will learn
- **Data types** — `int` (whole numbers), `float` (decimals), `bool` (`True`/`False`), `str` (text)
- **Type conversion** — changing a value's type safely, e.g. `float(42)` gives `42.0`
- **Arithmetic operators** — including `//` floor division, `%` remainder and `**` power
- **Comparison operators** — always answer `True` or `False`
- **Logical operators** — combining conditions with `and`, `or`, `not`
- Why `input()` always returns a string, and how to convert it before maths

## 🏋️ Practice exercise
Add a BMI example: ask for weight (kg) and height (m), compute `bmi = weight / (height ** 2)`, and print whether `18.5 <= bmi < 25` (healthy range) using comparison + logical operators.

## 🤝 Contributing / ideas to extend
- Detect `list`, `tuple` and `dict` values too
- Add assignment operators (`+=`, `-=`, `*=`) demo
- Add a quiz mode that asks "what type is this?" and keeps score

Pull requests and ideas are welcome!

## 📄 Licence
MIT — free to use, copy, and modify. See [LICENSE](LICENSE).

---
🚀 **Day 2 of 60** in my 60-day GitHub series — one useful repo every day.
Follow along: [@Abhi7849](https://github.com/Abhi7849)
