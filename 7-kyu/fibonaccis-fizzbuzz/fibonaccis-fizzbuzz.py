def fibs_fizz_buzz(n):
    a, b = 1, 1
    result = []
    for i in range(n):
        if a % 15 == 0:
            result.append("FizzBuzz")
        elif a % 5 == 0:
            result.append("Buzz")
        elif a % 3 == 0:
            result.append("Fizz")
        else:
            result.append(a)
        a, b = b, a + b
    return result