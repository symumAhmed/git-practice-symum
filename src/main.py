"""Main program: prints author info and runs a calculator demo."""

import os
import sys
from datetime import date

# Lets you import utils.py whether you run from the repo root or src/
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from utils import add, subtract, multiply

def main():
    print("Name: Symum")
    print("Date:", date.today())
    print()
    print("Calculator Demo")
    print("10 + 5 =", add(10, 5))
    print("10 - 5 =", subtract(10, 5))
    print("10 * 5 =", multiply(10, 5))

if __name__ == "__main__":
    main()