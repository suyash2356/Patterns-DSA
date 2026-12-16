#1) Print Floyd's triangle with 5 rows, right-aligned so the columns line up neatly.
# 1 
# 2 3 
# 4 5 6 
# 7 8 9 10 
# 11 12 13 14 15 
rows = 5
count = 1
for i in range(1,rows+1):
    for j in range(1,i+1):
        print(count, end=" ")
        count += 1
    print()
    
#2) Print an alphabet diamond that counts up to the middle letter and back down.
#     A
#    ABA
#   ABCBA
#  ABCDCBA
# ABCDEDCBA
#  ABCDCBA
#   ABCBA
#    ABA
#     A
rows = 5
for i in range(1,rows+1):
    for j in range(rows,i,-1):
        print(" ", end="")
    for k in range(i):
        print(chr(ord("A")+k), end="")
    for l in range(i-2, -1, -1):
        print(chr(ord("A")+l), end="")
    print()
    
for i in range(rows-1,0,-1):
    for j in range(rows,i,-1):
        print(" ", end="")
    for k in range(i):
        print(chr(ord("A")+k), end="")
    for l in range(i-2, -1, -1):
        print(chr(ord("A")+l), end="")
    print()
    
 
#3) Print a hollow butterfly with 5 rows per wing.
# *        *
# **      **
# * *    * *
# *  *  *  *
# *   **   *
# *   **   *
# *  *  *  *
# * *    * *
# **      **
# *        *
rows = 5
for i in range(1,rows+1):
    for j in range(1,i+1):
        if(j==1 or j==i):
            print("*", end="")
        else:
            print(" ", end="")
    for k in range(rows,i,-1):
        print("  ", end="")
    for l in range(1,i+1):
        if(l==1 or l==i):
            print("*", end="")
        else:
            print(" ", end="")
    print()
for i in range(1,rows):
    for j in range(rows,i,-1):
        if(j==rows or j==i+1):
            print("*", end="")
        else:
            print(" ", end="")
    for k in range(1,i+1):
        print("  ", end="")
    for l in range(rows,i,-1):
        if(l==rows or l==i+1):
            print("*", end="")
        else:
            print(" ", end="")
    print()
    
    # or 

# for row in range(1, rows + 1):
#     for col in range(1, 2 * rows + 1):
#         if col == 1 or col == 2 * rows or col == row or col == 2 * rows - row + 1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()
# for row in range(rows, 0, -1):
#     for col in range(1, 2 * rows + 1):
#         if col == 1 or col == 2 * rows or col == row or col == 2 * rows - row + 1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


#4) Print a 5x5 grid where each cell shows row * col, but only where the row and column indexes are both even — spaces elsewhere.                
#    4       8    
                    
#    8      16  
rows = 5
for i in range(1,rows+1):
    for j in range(1,rows+1):
        if (i%2==0 and j%2==0):
            print(f"{i*j:4}", end="")
        else:
            print(" "*4, end="")
    print()
    

#5) Print a pyramid where the border is * and the inside is filled with the row number
#     *
#    *2*
#   *333*
#  *44444*
# *********
rows = 5
for i in range(1,rows+1):
    for j in range(rows,i,-1):
        print(" ", end="")
    for k in range(1,2*i):
        if(k==1 or k==2*i-1 or i==rows):
            print("*",end="")
        else:
            print(i, end="")   
    print() 

