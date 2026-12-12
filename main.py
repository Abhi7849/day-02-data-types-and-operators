"""Day 02 - Data Types & Operators: Type & Operator Explorer.

A beginner-friendly tool that:
1. Detects the type of a value you type (int, float, bool or str)
2. Shows safe type conversions
3. Demonstrates arithmetic, comparison and logical operators
   on two numbers, including a marks-percentage example.

No libraries needed. Run:  python3 main.py
Press Enter at any prompt to use the example value.
"""


def ask(prompt, example):
    """Ask a question; return the example if the user just presses Enter."""
    answer = input(f"{prompt} [{example}]: ").strip()
    return answer if answer else str(example)


def detect_type(text):
    """Return (value, type_name) for text typed by the user."""
    if text.lower() in ("true", "false"):
        return text.lower() == "true", "bool"
    try:
        return int(text), "int"
    except ValueError:
        pass
    try:
        return float(text), "float"
    except ValueError:
        return text, "str"


def show_conversions(value, type_name):
    """Show what this value becomes when converted to other types."""
    print(f"\n🔄 Conversions of {value!r} ({type_name}):")
    print(f"   str(value)   -> {str(value)!r}")
    if type_name in ("int", "float", "bool"):
        print(f"   int(value)   -> {int(value)}")
        print(f"   float(value) -> {float(value)}")
    print(f"   bool(value)  -> {bool(value)}  (empty / 0 is False, anything else True)")


def show_operators(a, b):
    """Demonstrate the main operator families on two numbers."""
    print(f"\n🧮 Arithmetic operators with a = {a}, b = {b}:")
    print(f"   a + b  = {a + b}      a - b  = {a - b}")
    print(f"   a * b  = {a * b}      a / b  = {a / b if b else 'cannot divide by 0'}")
    if b:
        print(f"   a // b = {a // b}  (floor division)   a % b = {a % b}  (remainder)")
    if abs(b) <= 10:
        print(f"   a ** b = {a ** b}  (power)")
    else:
        print("   a ** b = (skipped - exponent too big, result would be huge!)")

    print("\n⚖️  Comparison operators (answer is True or False):")
    print(f"   a == b -> {a == b}    a != b -> {a != b}")
    print(f"   a > b  -> {a > b}    a < b  -> {a < b}")
    print(f"   a >= b -> {a >= b}    a <= b -> {a <= b}")

    print("\n🔗 Logical operators:")
    print(f"   (a > 0) and (b > 0) -> {(a > 0) and (b > 0)}  (both must be True)")
    print(f"   (a > 0) or  (b > 0) -> {(a > 0) or (b > 0)}  (at least one True)")
    print(f"   not (a == b)        -> {not (a == b)}  (flips True/False)")


def marks_example(obtained, total):
    """A real-life operator example: percentage + pass check."""
    if total <= 0:
        print("\n🎓 Marks example skipped: total marks must be above 0.")
        return
    percentage = obtained / total * 100
    passed = percentage >= 40
    print("\n🎓 Real-life example - marks percentage:")
    print(f"   {obtained} / {total} * 100 = {percentage:.2f}%")
    print(f"   Passed (>= 40%)? {passed}")
    print(f"   Even score? {obtained % 2 == 0}  (uses % remainder operator)")


def main():
    print("🔢 Type & Operator Explorer")
    print("Press Enter to use the example value at any prompt.\n")

    raw = ask("Type any value (try 42, 3.14, True, or hello)", "42")
    value, type_name = detect_type(raw)
    print(f"\n✅ You typed {raw!r} -> Python type: {type_name}")
    show_conversions(value, type_name)

    print("\nNow two numbers for the operator demos:")
    a_text = ask("First number (a)", "85")
    b_text = ask("Second number (b)", "100")
    try:
        a = float(a_text)
        b = float(b_text)
        # Show whole numbers without a trailing .0
        a = int(a) if a.is_integer() else a
        b = int(b) if b.is_integer() else b
    except ValueError:
        print("⚠️  Those were not numbers, so using a = 85, b = 100 instead.")
        a, b = 85, 100

    show_operators(a, b)
    marks_example(a, b)
    print("\n✨ Done! Try again with different values to see types change.")


if __name__ == "__main__":
    main()
