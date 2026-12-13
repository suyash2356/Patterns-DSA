#1) Print a hollow rectangle of a width and height the user chooses.
# Enter the height of rectange:5
# Enter the width of rectangle:3
# ***
# * *
# * *
# * *
# ***
height = int(input("Enter the height of rectange:"))
width = int(input("Enter the width of rectangle:"))
for i in range(1, height+1):
    for j in range(1, width+1):
        if (i==1 or i==height or j==width or j==1):
            print("*", end="")
        else:
            print(" ", end="")
    print()


#2) Ask for a message and print it inside a neat box made of +, - and |.
# Enter you message:i love python
# +---------------+
# | i love python |
# +---------------+
message = input("Enter you message:")
width = len(message)+2
print("+" + "-"*width + "+")
print("| " + message + " |")
print("+" + "-"*width + "+")


#3) Print a triangle where each row's numbers descend from the row number down to 1.
# 1
# 2 1
# 3 2 1
# 4 3 2 1
rows = 5
for i in range(1, rows+1):
    count = i
    for j in range(1, i+1):
        print(count, end=" ")
        count = count - 1
    print()
    

#4) Print a triangle showing the squares of the numbers in each row.
# 1
# 1 4
# 1 4 9
# 1 4 9 16
rows = 5
for i in range(1, rows+1):
    for j in range(1, i+1):
        print(j*j, end=" ")
    print()



#5) Print a 5x5 grid showing the sum of each row and column index, so the diagonal pattern is visible.
#   0  1  2  3  4
#   1  2  3  4  5
#   2  3  4  5  6
#   3  4  5  6  7
#   4  5  6  7  8
for i in range(0,5):
    for j in range(0,5):
        print(f"{i+j:3}", end="")
    print()