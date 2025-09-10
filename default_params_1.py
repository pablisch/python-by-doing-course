def add(x = 10, y = 5):
    total = x + y
    print(f"{x} + {y} = {total}")
    return total

# custom params
sum1 = add(2, 3)

# using default params
sum2 = add()

# using NAMED param for y. x will take the default value
sum3 = add(y = 20)

# using NAMED param for y and x, and giving them in an unexpected order
sum4 = add(y = 20, x = 2)