n = int(input("Enter your number: "))

if n > 0 and (n & (n - 1)) == 0 and (n.bit_length() - 1) % 3 == 0:
    print( n, "is the power of 8")
else:
    print(n, "is not the power of 8")
