# 1) Print a plus sign in a 5x5 grid.
#   *
#   *
# *****
#   *
#   *
rows=5
for i in range(1,rows+1):
    for j in range(1,rows+1):
        if ((rows+1)//2==i or (rows+1)//2==j):
            print("*", end="")
        else:
            print(" ", end="")
    print()



#2) Print a half diamond (left-aligned) with 4 rows in the upper half.
# *
# **
# ***
# ****
# ***
# **
# *
rows=4
for i in range(1,rows+1):
    print(i*"*", end="")
    print()
for i in range(rows-1, 0,-1):
    print("*"*i, end="")
    print()



#3) Print an hourglass (sandglass) of stars with 5 rows in the upper half.
# *********
#  *******
#   *****
#    ***
#     *
#    ***
#   *****
#  *******
# *********
rows = 5
for i in range(rows, 0, -1):
    print(" " * (rows - i) + "*" * (2 * i - 1))
for j in range(2, rows + 1):
    print(" " * (rows - j) + "*" * (2 * j - 1))


#4) Print an 8x8 checkerboard using # and a space, alternating in both directions.
rows = 8
for i in range(1, rows+1):
    for j in range(1, rows+1):
        if(i%2==0):
            if (j%2==0):
                print("# ", end="")
            else:
                print("  ", end="")
        else:
            if(j%2==1):
                print("# ", end="")
            else:
                print("  ", end="")
    print()

# alternative: only one condition: if(i+j)%2==0:print("#"), else:print(" ")



#5) Print a zigzag wave across 9 columns and 3 rows.
# *   *   *
#  * * * *
#   *   *
for i in range(3):
    for j in range(9):
        if j % 4 == i or (i == 1 and j % 4 == 3):
            print("*", end="")
        else:
            print(" ", end="")
    print()