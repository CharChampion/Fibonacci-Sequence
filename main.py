a = int(input("Enter a number: "))

def sequence(n):
    if n == 1:
        return 1
    return n + sequence(n - 1)

print(sequence(a))