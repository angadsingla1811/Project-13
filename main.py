#Asteric pattern
a = int(input("Enter the times you want your pattern to appear: "))
for i in range(1, a + 1):
    print(" " * (a - i) + "*" * i)
