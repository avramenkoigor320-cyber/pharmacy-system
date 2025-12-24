import random

def jacobi_symbol(a, n):
    if a == 0: return 0
    if a == 1: return 1
    if a % 2 == 0:
        return jacobi_symbol(a // 2, n) * (1 if n % 8 in [1, 7] else -1)
    return jacobi_symbol(n % a, a) * (1 if a % 4 == 1 or n % 4 == 1 else -1)

def solovay_strassen(n, iterations=10):
    if n < 2: return False
    if n == 2: return True
    if n % 2 == 0: return False

    for _ in range(iterations):
        a = random.randint(2, n - 1)
        x = jacobi_symbol(a, n)
        if x == 0 or pow(a, (n - 1) // 2, n) != x % n:
            return False
    return True

print(f"Чи є число 101 простим? {solovay_strassen(101)}")