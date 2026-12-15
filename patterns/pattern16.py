#1) Show why a diamond needs its second loop to start at rows - 1 rather than rows, by printing both versions.
#   *
#  ***
# *****
#  ***
#   *
rows = 3
for i in range(1, rows+1):
    print(" "*(rows-i)+"*"*(2*i-1))
for i in range(rows-1,0,-1):
    print(" "*(rows-i)+"*"*(2*i-1))
#rows-1 is used in second loop, because diamond centre should contain single line, when second loop start with rows it print last line of first loop again.



#2) This should print a pyramid but prints a left-aligned triangle instead. Find and fix the bug.
#  *
#   ***
#    *****
#     *******
#      *********
rows = 5
for row in range(1, rows + 1):
    print(" " * row + "*" * (2 * row - 1))
    # Correct version
#     *
#    ***
#   *****
#  *******
# *********
rows = 5
for i in range(1, rows + 1):
    print(" " * (rows-i) + "*" * (2 * i - 1))
    
    
    
    
#3) This should print a 3x3 square of stars but prints one star per line. Find and fix the bug.
for row in range(3):
    for col in range(3):
        print("*")    
    #corrected version
# ***
# ***
# ***
for i in range(3):
    for j in range(3):
        print("*", end="")
    print()
# so it needs end="". And the outer loop needs its own bare print() to
# actually finish each row.



    
#4) This should print 5 rows but prints only 4. Find and fix the bug.
rows = 5
for row in range(1, rows):
    print("*" * row)
    #corrected version
# *
# **
# ***
# ****
# *****
rows = 5
for i in range(1,rows+1):
    print("*"*i)
# range stops BEFORE its second argument, so range(1, 5) gives 1-4.
# Counting rows from 1 always needs rows + 1 as the stop value.
    
    
    
    
#5) This hollow square is solid instead of hollow. Find and fix the bug.
size = 5
for row in range(size):
    for col in range(size):
        if row == 0 or row == size - 1 or col == 0 or col == size:
            print("*", end="")
        else:
            print(" ", end="")
    print()
    #corrected version
# *****
# *   *
# *   *
# *   *
# *****
size = 5
for row in range(size):
    for col in range(size):
        if row == 0 or row == size - 1 or col == 0 or col == size-1:
            print("*", end="")
        else:
            print(" ", end="")
    print()
# size - 1. As written it never matched, so the right edge was missing 
