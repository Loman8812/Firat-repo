input_number = int(input("Enter a number: "))


# ...existing code...
def square(number: int) -> int:
    return number * number

print('square is', square(input_number))

print('calculation:', input_number, '*', input_number, '=', square(input_number))
# ...existing code...