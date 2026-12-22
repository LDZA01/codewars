def no_odds(values):
    even = []
    for i in range(len(values)):
        if values[i] % 2 == 0:
            even.append(values[i])
    return even
    # Return list of only even values
    