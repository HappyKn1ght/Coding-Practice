"""
Task:
The provided code stub reads two integers, a and b, from STDIN.

1. Add logic to print two lines. The first line should contain the result of integer division, // .
2. The second line should contain the result of float division, / .

Note - No rounding or formatting is necessary.
"""

if __name__ == "__main__":
    a = int(input())
    b = int(input())

    print(a // b)  # integer division(floor division)
    print(a / b)  # float division
