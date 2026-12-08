#1) Print Pascal's triangle with 6 rows. Work each value out from the previous one using the combination formula — no lists needed.
# 1
# 1 1
# 1 2 1
# 1 3 3 1
# 1 4 6 4 1
# 1 5 10 10 5 1
rows = 6
for i in range(rows):
    value = 1
    line = ""
    for j in range(i+1):
        line += f"{value}"
        value = value * (i-j) // (j+1)
    print(line.strip())
    
    
#2) Print Pascal's triangle with 6 rows, centred so it forms a proper triangle.
#           1
#         1   1
#       1   2   1
#     1   3   3   1
#   1   4   6   4   1
# 1   5   10  10  5   1
rows = 6
for i in range(rows):
    value = 1
    line = ""
    for j in range(i+1):
        line += f"{value:<4}"
        value = value * (i - j) // (j + 1)
    print(" " * (2*(rows-i-1)) +line.strip())

#3) Print a full multiplication grid from 1x1 to 9x9 with aligned columns.
#    1   2   3   4   5   6   7   8   9
#    2   4   6   8  10  12  14  16  18
#    3   6   9  12  15  18  21  24  27
#    4   8  12  16  20  24  28  32  36
#    5  10  15  20  25  30  35  40  45
#    6  12  18  24  30  36  42  48  54
#    7  14  21  28  35  42  49  56  63
#    8  16  24  32  40  48  56  64  72
#    9  18  27  36  45  54  63  72  81
rows = 9
for i in range(1, rows+2):
    for j in range(1,rows+2):
        print(f"{i*j:4}", end=" ")
    print()


#4) Print a multiplication grid with a header row and column, separated by rules.
#     |    1    2    3    4    5
# ------------------------------
#   1 |    1    2    3    4    5
#   2 |    2    4    6    8   10
#   3 |    3    6    9   12   15
#   4 |    4    8   12   16   20
#   5 |    5   10   15   20   25
size = 5
header = "    |" 
for i in range(1, size + 1):
    header += f"{i:5}"
print(header) #print first row
print("-" * len(header)) #print second dash row
 
for i in range(1, size + 1):
    line = f"{i:3} |" #print first coulmn along with |
    for j in range(1, size + 1): 
        line += f"{i * j:5}"
    print(line)


#5) Ask for 5 values and print a horizontal bar chart, one row per value, using # blocks.
for i in range(1,6):
    list = int(input(f"Enter any value for {i} row:"))
    print(i, end=": ")
    for j in range(1,list+1):
        print("#", end="")
    print()
