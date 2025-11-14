print("Right Angle Triangle")

rows = int(input("Enter number of rows: "))

print("\n--- Star Triangle ---")
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end="")
    print()

