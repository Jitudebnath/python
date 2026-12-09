def print_descending(n):
    if n == 0:   # base case
        return
    print(n)
    print_descending(n - 1)  # recursive call


def print_ascending(n):
    if n == 0:   # base case
        return
    print_ascending(n - 1)  # recursive call first
    print(n)


# Main program
if __name__ == "__main__":
    n = int(input("Enter n: "))

    print("Descending (n → 1):")
    print_descending(n)

    print("Ascending (1 → n):")
    print_ascending(n)



