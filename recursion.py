def factorial(n):
    """
    Calculate factorial of n using recursion.
    
    Args:
        n: Non-negative integer
    
    Returns:
        Factorial of n
    """
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


def sum_of_digits(n):
    """
    Calculate sum of digits using recursion.
    
    Args:
        n: Positive integer
    
    Returns:
        Sum of all digits
    """
    if n == 0:
        return 0
    else:
        return n % 10 + sum_of_digits(n // 10)


def power(base, exponent):
    """
    Calculate base^exponent using recursion.
    
    Args:
        base: The base number
        exponent: Non-negative integer exponent
    
    Returns:
        base raised to the power of exponent
    """
    if exponent == 0:
        return 1
    else:
        return base * power(base, exponent - 1)


def reverse_string(s):
    """
    Reverse a string using recursion.
    
    Args:
        s: String to reverse
    
    Returns:
        Reversed string
    """
    if len(s) == 0:
        return s
    else:
        return s[-1] + reverse_string(s[:-1])


def sum_of_list(lst):
    """
    Calculate sum of list elements using recursion.
    
    Args:
        lst: List of numbers
    
    Returns:
        Sum of all elements
    """
    if len(lst) == 0:
        return 0
    else:
        return lst[0] + sum_of_list(lst[1:])


def gcd(a, b):
    """
    Calculate Greatest Common Divisor using Euclidean algorithm (recursive).
    
    Args:
        a, b: Two positive integers
    
    Returns:
        GCD of a and b
    """
    if b == 0:
        return a
    else:
        return gcd(b, a % b)


def binary_search(arr, target, left, right):
    """
    Search for target in sorted array using binary search (recursive).
    
    Args:
        arr: Sorted list
        target: Element to search for
        left: Left index
        right: Right index
    
    Returns:
        Index of target if found, -1 otherwise
    """
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search(arr, target, left, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, right)


def tower_of_hanoi(n, source, destination, auxiliary):
    """
    Solve Tower of Hanoi puzzle using recursion.
    
    Args:
        n: Number of disks
        source: Source rod
        destination: Destination rod
        auxiliary: Auxiliary rod
    """
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    
    tower_of_hanoi(n - 1, source, auxiliary, destination)
    print(f"Move disk {n} from {source} to {destination}")
    tower_of_hanoi(n - 1, auxiliary, destination, source)


if __name__ == "__main__":
    print("=== Recursion Examples ===\n")
    
    # Factorial
    print(f"Factorial of 5: {factorial(5)}")
    
    # Sum of digits
    print(f"Sum of digits of 12345: {sum_of_digits(12345)}")
    
    # Power
    print(f"2 raised to power 5: {power(2, 5)}")
    
    # Reverse string
    print(f"Reverse of 'hello': {reverse_string('hello')}")
    
    # Sum of list
    numbers = [1, 2, 3, 4, 5]
    print(f"Sum of {numbers}: {sum_of_list(numbers)}")
    
    # GCD
    print(f"GCD of 48 and 18: {gcd(48, 18)}")
    
    # Binary search
    sorted_arr = [1, 3, 5, 7, 9, 11, 13, 15]
    target = 7
    result = binary_search(sorted_arr, target, 0, len(sorted_arr) - 1)
    print(f"Binary search for {target} in {sorted_arr}: Index {result}")
    
    # Tower of Hanoi
    print("\nTower of Hanoi with 3 disks:")
    tower_of_hanoi(3, 'A', 'C', 'B')
