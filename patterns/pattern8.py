# #1) Print a centred number palindrome pyramid.
# #     1
# #    121
# #   12321
# #  1234321
# # 123454321
# for i in range(1, 6):
#     line = " "*(5 - i)
#     for j in range(1, i+1):
#         line += f"{j}"
#     for k in range(i-1, 0, -1):
#         line += f"{k}"
#     print(line)

# #2) Print a triangle of alternating 1s and 0s, where each row starts with 1.
# # 1
# # 10
# # 101
# # 1010
# # 10101
# for i in range(1,6):
#     for j in range(1,i+1):
#         if(j%2==0):
#             print(0, end="")
#         else:
#             print(1, end="")
#     print()


#3) Print a butterfly pattern with 4 rows per wing.
# *      *
# **    **
# ***  ***
# ********
# ********
# ***  ***
# **    **
# *      *
# for i in range(1,5):
#     for j in range(1,i+1):
#         print("*", end="")
#     for k in range(4, i, -1):
#         print("  ", end="")
#     for l in range(1,i+1):
#         print("*", end="")
#     print()
# for i in range(1,5):
#     for j in range(5,i,-1):
#         print("*", end="")
#     for k in range(1,i):
#         print("  ", end="")
#     for l in range(5,i,-1):
#         print("*", end="")
#     print()

#           or
# rows = 4
# for i in range(1, rows+1):
#     print("*"*i+" "*(2*(rows-i))+"*"*i)
# for j in range(rows, 0, -1):
#     print("*"*j+" "*(2*(rows-j))+"*"*j)
        

# #4) Print a mirrored right triangle: right-aligned stars with no leading gaps visible.
#     *
#    **
#   ***
#  ****
# *****
# for i in range(1,6):
#     for j in range(5,i,-1):
#         print(" ", end="")
#     for k in range(1,i+1):
#         print("*", end="")
#     print()
    
# #         or 

# rows = 5
# for i in range(1, rows+1):
#     print(" "*(rows-i) + "*"*i)


#5) Print an X (cross) pattern in a 5x5 grid.
# *   *
#  * *
#   *
#  * *
# *   *
for i in range(5):
    for j in range(5):
        if (i==j or j==5-1-i):
            print("*", end="")
        else:
            print(" ", end="")
    print()
