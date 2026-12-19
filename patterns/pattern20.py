#1) Explain the universal structure behind every pattern in this topic, and demonstrate it by building one pattern step by step.
# To print any type of pattern we need to see how star are printed in row & column. 
#For that we need to use 2 loop, outer loop which iterate through rows, and innner loop which iterate through columns. And depending on there position print required things. 

#Example: To print start pyramid
#     * 
#    * * 
#   * * * 
#  * * * * 
# * * * * * 
#outer loop interate through rows
for i in range(1,6): 
    #inner loop to print inverted space triangle using i
    for j in range(5,i,-1):
        print(" ", end="") #end is use to print next thing on same line
    #inner second loop to print start triangle each row print that number of start.
    for k in range(1,i+1): 
        print("* ", end="")#extra space with start is use to print pyramid neatly.
    print() # this print is use to change rows after each iteration of i
    
    
    
    
#2) Explain the general rule for making any solid pattern hollow, and demonstrate it on a square and a triangle.
# to print hollow shape pattern, print border elements as start and inner elements as empty space

#Example: Hollow square, it has 4 side so it need four condition to print border start
# *****
# *   *
# *   *
# *   *
# *****
size=5
for i in range(size):
    for j in range(size):
        if i==0 or i==size-1 or j==0 or j==size-1:
            print("*", end="")
        else:
            print(" ", end="")
    print()
    
#Example 2: Hollow triangle, it has 3 side so only 3 condition will need to print start border
# *
# **
# * *
# *  *
# *****
for i in range(size):
    for j in range(i+1):
        if i==size-1 or j==0 or j==i:
            print("*", end="")
        else:
            print(" ", end="")
    print()
    
    
    
    
#3)Explain how Pascal's triangle can be printed without storing any previous row, and prove the values are correct for 7 rows.
rows = 7
for i in range(rows):
    value = 1
    line = ""
    for j in range(i+1):
        line += f"{value}"
        value = value * (i-j) // (j+1)
    print(line.strip())
#Entry C(i,j) relates to the one before it by
# C(i, j+1) = C(i,j)*(i-j)/(j+1)
#So each value is produced from the previous value in the same row
#nothing from the row above is needed, which is why no list is required
#the // stays exact because the running value is always a whole number



#4) Given a pattern you have never seen, describe the method for working out its formula — then apply it to derive and print this one.
# 1
# 2 3
# 4 5 6
# 7 8 9 10
# Method:
#   1. Count the rows and note how many items each row holds.
#      Here row 1 has 1 item, row 2 has 2 -- so count == row.
#   2. Ask whether the values restart each row or continue.
#      Here they continue, so the counter must live OUTSIDE both loops.
#   3. Write the inner loop over the item COUNT, not the values.
count = 1
for i in range(1, 5):
    for j in range(1, i+1):
        print(count, end=" ")
        count += 1
    print()
# Step 2 is the one people miss. "Does it reset?" decides whether the
# counter is declared inside or outside the outer loop, and that single
# choice separates Floyd's triangle from an ordinary number triangle.




#5) Build a Pattern Gallery — the fullest demonstration of this topic. For a single size of 5, print, each with a heading: a solid pyramid, an inverted pyramid, a diamond, a hollow square, an X, Floyd's triangle and Pascal's triangle.
# ==============================
#            PYRAMID            
# ==============================
#     *
#    ***
#   *****
#  *******
# *********
size = 5
 
print("=" * 30)
print("PYRAMID".center(30))
print("=" * 30)
for i in range(1, size + 1):
    print(" " * (size - i) + "*" * (2 * i - 1))
# ==============================
#        INVERTED PYRAMID       
# ==============================
# *********
#  *******
#   *****
#    ***
#     *
print("\n" + "=" * 30)
print("INVERTED PYRAMID".center(30))
print("=" * 30)
for i in range(size, 0, -1):
    print(" " * (size - i) + "*" * (2 * i - 1))
# ==============================
#            DIAMOND            
# ==============================
#     *
#    ***
#   *****
#  *******
# *********
#  *******
#   *****
#    ***
#     *
print("\n" + "=" * 30)
print("DIAMOND".center(30))
print("=" * 30)
for i in range(1, size + 1):
    print(" " * (size - i) + "*" * (2 * i - 1))
for i in range(size - 1, 0, -1):
    print(" " * (size - i) + "*" * (2 * i - 1))
# ==============================
#         HOLLOW SQUARE         
# ==============================
# *****
# *   *
# *   *
# *   *
# *****
print("\n" + "=" * 30)
print("HOLLOW SQUARE".center(30))
print("=" * 30)
for i in range(size):
    for j in range(size):
        if i == 0 or i == size - 1 or j == 0 or j == size - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()
# ==============================
#           X PATTERN           
# ==============================
# *   *
#  * * 
#   *  
#  * * 
# *   *
print("\n" + "=" * 30)
print("X PATTERN".center(30))
print("=" * 30)
for i in range(size):
    for j in range(size):
        if j == i or j == size - 1 - i:
            print("*", end="")
        else:
            print(" ", end="")
    print()
# ==============================
#        FLOYD'S TRIANGLE       
# ==============================
#    1
#    2   3
#    4   5   6
#    7   8   9  10
#   11  12  13  14  15
print("\n" + "=" * 30)
print("FLOYD'S TRIANGLE".center(30))
print("=" * 30)
count = 1
for i in range(1, 5):
    for j in range(1, i+1):
        print(count, end=" ")
        count += 1
    print()
# ==============================
#       PASCAL'S TRIANGLE       
# ==============================
#            1
#          1   1
#        1   2   1
#      1   3   3   1
#    1   4   6   4   1
print("\n" + "=" * 30)
print("PASCAL'S TRIANGLE".center(30))
print("=" * 30)
for i in range(size):
    value = 1
    line = ""
    for j in range(i + 1):
        line += f"{value:4}"
        value = value * (i - j) // (j + 1)
    print(" " * (2 * (size - i - 1)) + line.rstrip())