# #1) Print a growing triangle where each row repeats its own letter.

# for i in range(5):
#     for j in range(i+1):
#         print(chr(ord("A")+i), end=" ")
#     print()



    
# #2) Print a right-aligned triangle by putting spaces before the stars.
# for i in range(1,6):
#     for j in range(5-i):
#         print(" ", end="")
    
#     for k in range(i):
#         print("*", end="")
#     print()
for row in range(1, 6):
    print(" " * (5 - row) + "*" * row)
# Spaces and stars always add up to 5, so as one grows the other shrinks.



# #3) Print a right-aligned shrinking triangle.
# for i in range(0,5):
#     for j in range(i):
#         print(" ", end="")
    
#     for k in range(5-i):
#         print("*", end="")
        
#     print()
for row in range(5):
    print(" " * row + "*" * (5 - row))



# #4) Ask the user for a width and a height, then print a solid rectangle of stars that size.
# w = int(input("Enter the width:"))
# l = int(input("Enter the length:"))
# for i in range(0,l):
#     for j in range(0,w):
#         print("*", end=" ")
#     print()
width = int(input("Width: "))
height = int(input("Height: "))
 
for row in range(height):
    print("*" * width)


    
#5) Print a triangle where each row shows the row number at the front, then that many stars.
# 1 *
# 2 **
# 3 ***
# 4 ****
# 5 *****
# count=1
# for i in range(5):
#     print(count, end=" ")
#     for j in range(i+1):
#         print("*", end="")
#     count = count + 1
#     print()
    
for row in range(1, 6):
    print(f"{row} " + "*" * row)