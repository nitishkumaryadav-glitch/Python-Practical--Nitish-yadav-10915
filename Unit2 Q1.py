count = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def binary_search(arr, key):
    low, high = 0, len(arr)-1

    while low <= high:
        mid = (low + high)//2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid+1
        else:
            high = mid-1

    return -1

def calculate(a, b=10):
    global count
    count += 1
    return a+b

numbers = [10, -5, 20, 8, -2, 15]

print("Fibonacci:", fibonacci(6))
print("Sum:", calculate(20))
print("Keyword Argument:", calculate(b=5, a=10))
print("Total Operations:", count)

positive = list(filter(lambda x: x >= 0, numbers))
even = list(filter(lambda x: x % 2 == 0, positive))
square = list(map(lambda x: x**2, even))

print("Original:", numbers)
print("Positive:", positive)
print("Even:", even)
print("Squared:", square)

arr = [2, 4, 6, 8, 10]
print("Binary Search:", binary_search(arr, 8))