'''
Cinthya Calderon-Hernandez
CSMC 111
Spring 2026
Using math and random Libraries
'''

#Using ChatGPT 


import random
import math

def generate_random_numbers(count=5, lower=1, upper=100):
    #Generate a list of random integers.
    numbers = []
    for _ in range(count):
        try:
            num = random.randint(lower, upper)
            numbers.append(num)
        except Exception as e:
            print(f"Error generating random number: {e}")
    return numbers


def calculate_square_root(number):
    #Calculate square root of a number
    try:
        return math.sqrt(number)
    except Exception as e:
        print(f"Error calculating square root for {number}: {e}")
        return None


def main():
    try:
        numbers = generate_random_numbers()

        for num in numbers:
            sqrt_value = calculate_square_root(num)
            if sqrt_value is not None:
                print(f"Number: {num}, Square Root: {sqrt_value}")

    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()