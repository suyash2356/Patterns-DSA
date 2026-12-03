# Print a hollow 5x5 square — stars only on the border.
# *****
# *   *
# *   *
# *   *
# *****
# n=5
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if(j==1 or j==n or i==1 or i==n):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()




# #2) Print a hollow right-angled triangle with 5 rows.
# # *
# # **
# # * *
# # *  *
# # *****
# for i in range(6):
#     for j in range(i):
#         if (i==0 or j==0 or i==5 or j==i-1):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()




#3)Print a hollow pyramid with 5 rows.
#     *
#    * *
#   *   *
#  *     *
# *********
# rows = 5
# for i in range(1, rows + 1):
#     line = " " * (rows - i)
#     for j in range(1, 2*i):
#         if (j==1 or j==2*i-1 or i==rows):
#             line += "*"
#         else:
#             line += " "
#     print(line)




#4) Print a solid diamond of stars with 5 rows in the upper half.
#     *
#    ***
#   *****
#  *******
# *********
#  *******
#   *****
#    ***
#     *
# rows = 5
# for i in range(1, rows+1):
#     space = " "*(rows-i)
#     star = "*"*(2*i-1)
#     print(space + star)
# for i in range(rows-1, 0, -1):
#     space = " "*(rows-i)
#     star = "*"*(2*i-1)
#     print(space+star)



# Print a hollow diamond with 5 rows in the upper half.
#     *
#    * *
#   *   *
#  *     *
# *       *
#  *     *
#   *   *
#    * *
#     *
rows = 5
for i in range(1, rows + 1):
    line = " " * (rows - i)
    for j in range(1, 2*i):
        if (j==1 or j==2*i-1):
            line += "*"
        else:
            line += " "
    print(line)
    
for i in range(rows-1, 0, -1):
    line = " "*(rows-i)
    for j in range(1, 2*i):
        if(j==1 or j==2*i-1):
            line += "*"
        else:
            line += " "
    print(line)