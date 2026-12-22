def solution(digits):
    maxv = 0;
    for i in range(len(digits) - 4):
        maxv = max(maxv, int(digits[i:i+5]))
    return maxv