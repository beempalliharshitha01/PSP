# increasing right angle triangle
n=5
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()


# inverted right angle triangle
n=5
for i in range(n, 0, -1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()



# right aligned star triangle
n=5
for i in range(1, n + 1):
    for s in range(n - i):
         print(" ", end=" ")
    for j in range(i):
        print("*", end=" ")
    print()    



# full pyramid star pattern
n=5
for i in range(1, n + 1):
    for s in range(n - i):
        print(" ", end=" ")
    for j in range(2 * i - 1):
        print("*", end=" ")
    print()    