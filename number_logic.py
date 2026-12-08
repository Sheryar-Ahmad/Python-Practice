def get_even_numbers(nums):
    evens = []
    for n in nums:
        if n % 2 == 0:
            evens.append(n)
    return evens

def get_odd_numbers(nums):
    odds = []
    for n in nums:
        if n % 2 != 0:
            odds.append(n)
    return odds

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def reverse_number(n):
    reversed_num = 0
    while n > 0:
        last_digit = n % 10
        reversed_num = (reversed_num * 10) + last_digit
        n = n // 10
    return reversed_num

def sum_of_digits(n):
    total = 0
    while n > 0:
        total += n % 10
        n = n // 10
    return total

# main stuff
if __name__ == "__main__":
    numbers = [12, 7, 5, 8, 33, 40, 91]
    
    print("Evens:", get_even_numbers(numbers))
    print("Odds:", get_odd_numbers(numbers))
    
    print("Factorial of 5:", factorial(5))
    
    print("Reverse 1234:", reverse_number(1234))
    
    print("Sum of digits in 987:", sum_of_digits(987))
