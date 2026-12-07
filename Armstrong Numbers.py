def is_armstrong(n):
    """Return (True or False, digit steps). One step = one digit taken off with % 10."""
    d = len(str(n))
    total = 0
    steps = 0
    temp = n
    while temp > 0:
        digit = temp % 10
        total = total + digit ** d
        temp = temp // 10
        steps = steps + 1
    return total == n, steps


for n in [0, 1, 9, 10, 153, 154, 370, 371, 407, 9474]:
    ok, steps = is_armstrong(n)
    if ok:
        print(f"{n:>5} is an Armstrong number        digit steps = {steps}")
    else:
        print(f"{n:>5} is not an Armstrong number    digit steps = {steps}")