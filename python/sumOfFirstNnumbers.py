# ==========================================
# Question 4: Recursive Programs Suite
# ==========================================

# a. To find the sum of first N natural numbers
def sum_natural(n):
    if n <= 1:
        return n
    return n + sum_natural(n - 1)


# b. To find the factorial of a number
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# c. To find the Nth term of a Fibonacci series
def fibonacci_nth(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci_nth(n - 1) + fibonacci_nth(n - 2)


# d. To generate N terms of a Fibonacci series
def generate_fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    # Recursively get the list for n-1 terms, then append the next term
    fibs = generate_fibonacci(n - 1)
    fibs.append(fibs[-1] + fibs[-2])
    return fibs


if __name__ == "__main__":
    print("=== Recursion Test Suite ===")
    
    # Test Sum of first 5 natural number
    n = 5
    print(f"a. Sum of first {n} natural numbers: {sum_natural(n)}")
    
    # Test Factorial of 5 
    num = 5
    print(f"b. Factorial of {num}: {factorial(num)}")
    
    #6th term of Fibonacci 
    term = 6
    print(f"c. The {term}th term of Fibonacci series: {fibonacci_nth(term)}")
    
    # Generate first 7 terms of Fibonacci series
    terms_count = 7
    print(f"d. Generating first {terms_count} terms of Fibonacci: {generate_fibonacci(terms_count)}")
