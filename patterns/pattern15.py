#1) Print a hollow diamond made of numbers, where each edge shows the row number.
#     1
#    2 2
#   3   3
#  4     4
# 5       5
#  4     4
#   3   3
#    2 2
#     1
rows = 5
for i in range(1, rows+1):
    for j in range(rows, i, -1):
        print(" ", end="")
    for k in range(1, i):
        if(i == 1 or k == 1):
            print(i, end="")
        else:
            print(" ", end="")
    for l in range(1, i+1):
        if(l == rows or l == i):
            print(i, end="")
        else:
            print(" ", end="")
    print()
count = rows - 1
for i in range(1, rows):
    for j in range(1, i+1):
        print(" ", end="")
    for k in range(rows, i, -1):
        if(k == rows):
            print(count, end="")
        else:
            print(" ", end="")
    for l in range(rows-1, i, -1):
        if(l == i+1):
            print(count, end="")
        else:
            print(" ", end="")
    count -= 1
    print()
    
    # or
    
# rows = 5
# for i in range(1, rows+1):
#     line = " " * (rows-i)
#     for j in range(1,2*i):
#         if (j==1 or j==2*i-1):
#             line += str(i)
#         else:
#             line += " "
#     print(line)
# for i in range(rows-1, 0 ,-1):
#     line = " "* (rows-i)
#     for j in range(1,2*i):
#         if (j==1 or j==2*i-1):
#             line += str(i)
#         else:
#             line += " "
#     print(line)



#2) Print a 7x7 grid of concentric square rings, where each cell shows how far it is from the border.
# 1111111
# 1222221
# 1233321
# 1234321
# 1233321
# 1222221
# 1111111
size = 7
for i in range(size):
    for j in range(size):
        top = i
        bottom = size - 1 - i
        left = j
        right = size - 1 - j
        nearest = top
        if bottom < nearest:
            nearest = bottom
        if left < nearest:
            nearest = left
        if right < nearest:
            nearest = right
        print(nearest+1, end="")
    print()
    
    
    
    
#3) Print a 7x7 square with a border of *, an inner border of spaces, and a solid * core — three concentric layers.
# *******
# *     *
# * *** *
# * * * *
# * *** *
# *     *
# *******
size = 7
for row in range(size):
    for col in range(size):
        top = row
        bottom = size - 1 - row
        left = col
        right = size - 1 - col
        nearest = top
        if bottom < nearest:
            nearest = bottom
        if left < nearest:
            nearest = left
        if right < nearest:
            nearest = right
        if nearest % 2 == 0:
            print("*", end="")
        else:
            print(" ", end="")
    print()




#4) Print a diamond of stars sitting inside a hollow square, both 9 wide.
#######
#  *  #
# *** #
#*****#
# *** #
#  *  #
#######
size = 7
middle = size // 2
for i in range(size):
    for j in range(size):
        on_border = (i == 0 or i == size - 1 or j == 0 or j == size - 1)
        distance = abs(i - middle) + abs(j - middle)
        if on_border:
            print("#", end="")
        elif distance <= middle - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()




#5) Explain, with working code, the general formula for a centred pyramid of any height — showing how the space count and star count relate to the row number.
# --------------------------------------------
# 1     5        1            *
# 2     4        3           ***
# 3     3        5          *****
# 4     2        7         *******
# 5     1        9        *********
# 6     0        11      ***********
rows = 6
# Print table headings
print(f"{'Row':<6}{'Spaces':<9}{'Stars':<8}Pattern")
print("-" * 44)
# Generate each row of the pyramid
for row in range(1, rows + 1):
    # Spaces decrease from rows-1 to 0
    spaces = rows - row
    # Stars increase using odd numbers: 1, 3, 5, 7...
    stars = 2 * row - 1
    # Display calculations and the actual pyramid row
    print(f"{row:<6}{spaces:<9}{stars:<8}{' ' * spaces}{'*' * stars}")

