import os
import time
import sys
from pathlib import Path

# Add current directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

import importlib.util

# Import functions from functions.library.py
spec = importlib.util.spec_from_file_location(
    'functions_library',
    path(_file_).parent / 'functions.library.py'
)
functions_lib = importlib.util.module_from_spec(spec)
spec.loader.exec_module(functions_lib)

# extracting functions from the library
cubic_numbers = functions_lib.cubic_numbers
square_numbers = functions_lib.square_numbers
arithmetic_sequence = functions_lib.arithmetic_sequence
geometric_sequence = functions_lib.geometric_sequence
generate_primes = functions_lib.generate_primes
divisibility_sequence = functions_lib.divisibility_sequence
get_even_numbers = functions_lib.get_even_numbers
get_odd_numbers = functions_lib.get_odd_numbers
disaplay_pattern = functions_lib.display_pattern

def clear_screen():
    # clear the console screen based on the operating system
    if os.name == 'nt': # for windows
        os.system('cls')
    else:  # for unix/linux/mac
        os.system('clear')

# the first paragraph (..............introduction)
print("=" * 60)
print("Welcome to the Number Pattern Program!")
print("=" * 60)
time.sleep(3)
clear_screen()

print("Hello! This program will help you explore various number patterns.")
print("Patterns are everywhere in mathematics and in nature.")
time.sleep(6)
clear_screen()

print("We will explore 8 different types of number patterns.")
print("You will choose which pattern you want to view and learn about.")
time.sleep(6) 
clear_screen()

print("Get ready to discover thw beauty of numbers and how they relate to each other!")
time.sleep(4)
clear_screen()


print("=" * 60)
print("  NUMBER PATTERN MENU")
print("=" * 60)
print()
print(" 1. Even Numbers Pattern")
print(" 2. Odd Numbers Pattern")
print(" 3. Prime Numbers Pattern")
print(" 4. Divisibility Pattern")
print(" 5. Arithmetic Sequence Pattern")
print(" 6. Geometric Sequence Pattern")
print(" 7. Square Numbers Pattern")
print(" 8. Cubic Numbers Pattern")
print()
print("=" * 60)



#number pattern generator............

# user input for pattern selection.
print("Would you like to explore one of these number patterns? Please choose a number from the list above.")
pattern_choice = input("Enter the number of the pattern you want to explore (1-8):")

#get the number of terms to generate
try:
    num_terms = int(input("How many terms would you like to see?"))
    if num_terms <= 0:
        print("Please enter a positive number.")
except ValueError:
    print("Please enter a valid integer.")
else:
    clear_screen()
    
    if pattern_choice == "1":
        pattern = get_even_numbers(num_terms * 2)[:num_terms] # Generate enough even numbers to display the requested number of terms
        display_pattern("Even Numbers Pattern", pattern)
        
    elif pattern_choice == "2":
        pattern = get_odd_numbers(num_terms * 2)[:num_terms] # Generate enough odd numbers to display the requested number of terms
        display_pattern("Odd Numbers Pattern", pattern)

    elif pattern_choice == "3":
        pattern = generate_primes(num_terms)
        display_pattern("Prime Numbers Pattern", pattern)

    elif pattern_choice == "4":
        divisor = int(input("Enter a number to find its divisibility pattern: "))
        pattern = divisibility_sequence(num_terms, divisor)
        display_pattern(f"Divisibility Pattern for {divisor}", pattern)

    elif pattern_choice == "5":
        first_term = int(input("Enter the first term of the arithmetic sequence: "))
        common_difference = int(input("Enter the common difference: "))
        pattern = arithmetic_sequence(num_terms, first_term, common_difference)
        display_pattern("Arithmetic Sequence Pattern", pattern)

    elif pattern_choice == "6":
        first_term = int(input("Enter the first term of the geometric sequence: "))
        common_ratio = int(input("Enter the common ratio: "))
        pattern = geometric_sequence(num_terms, first_term, common_ratio)
        display_pattern("Geometric Sequence Pattern", pattern)

    elif pattern_choice == "7":
        pattern = square_numbers(num_terms)
        display_pattern("Square Numbers Pattern", pattern)

    elif pattern_choice == "8":
        pattern = cubic_numbers(num_terms)
        display_pattern("Cubic Numbers Pattern", pattern)
    else:
        print("Invalid choice. Please select a number between 1 and 8.")

    #-- CLOSING MESSAGE
    if pattern_choice in ["1", "2", "3", "4", "5", "6", "7", "8"]:
        print("Thank you for exploring number patterns!")
        print("Run the program again to explore more patterns or different numbers of terms.")
        print("Goodbye!")