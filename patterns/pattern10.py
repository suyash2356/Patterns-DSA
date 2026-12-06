# 1) Print a hollow inverted pyramid with 5 rows.
# *********
#  *     *
#   *   *
#    * *
#     *
rows = 5
for i in range(rows,0,-1):
    line = " " * (rows-i)
    for j in range(1,2*i):
        if (j==1 or j==2*i-1 or i==rows):
            line += "*"
        else:
            line += " "
    print(line)


    
#2) Print a staircase of 5 steps, where each step is a block of stars one wider than the last, right-aligned.
    #
   ##
  ###
 ####
#####
steps = 5
for step in range(1, steps + 1):
    print(" " * (steps - step) + "#" * step)


#3)Print two right triangles side by side, separated by 4 spaces.
# *        *
# **      **
# ***    ***
# ****  ****
# **********
for i in range(1,6):
    for j in range(i):
        print("*", end="")
    for k in range(5,i,-1):
        print("  ", end="")
    for l in range(i):
        print("*", end="")
    print()
#    or
# rows=5
# for i in range(1, rows+1):
#     print("*"*i + " "*(2*(rows-i))+"*"*i)


#4)Ask the user for a character and a height, then print a pyramid made of that character.
# Enter the character:a
# Enter the height of pyramid:5
#     a
#    aaa
#   aaaaa
#  aaaaaaa
# aaaaaaaaa
char = input("Enter the character:")
height = int(input("Enter the height of pyramid:"))
for i in range(1,height+1):
    line = " "*(height-i)
    print(line + char*(2*i-1), end="")
    print()

#5) Print a centred alphabet pyramid that counts up then back down.
#     A
#    ABA
#   ABCBA
#  ABCDCBA
# ABCDEDCBA
rows=5
for i in range(1, rows+1):
    line = " "*(rows - i)
    for j in range(i):
        line += chr(ord("A")+j)
    for k in range(i-2, -1, -1):
        line += chr(ord("A")+k)
    print(line)