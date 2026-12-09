"""Armstrong numbers from 1 to N"""


def is_armstrong(num):
    temp = num
    digits = len(str(num))
    total = 0

    while temp > 0:
        rem = temp % 10
        total += rem**digits
        temp //= 10

    return total == num


def print_armstrong(n):
    print("Armstrong numbers:")

    for i in range(1, n + 1):
        if is_armstrong(i):
            print(i, end=" ")


n = int(input("Enter N: "))

print_armstrong(n)
