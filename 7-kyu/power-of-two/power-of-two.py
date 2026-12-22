def power_of_two(x):
    if x == 0:
        return False
    while(x > 1):
        if x % 2 != 0:
            return False
        else:
            x //= 2    
    return True
  # your code here