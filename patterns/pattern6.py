# #1) Print a centred pyramid of stars with 5 rows.
#     *
#    ***
#   *****
#  *******
# *********
# for i in range(1,6):
#     for j in range(5-i):
#         print(" ", end="")
#     for k in range(i):
#         print("*", end="")
#     for l in range(i-1):
#         print("*", end="")
#     print()

    #or
    
# rows = 5
# for row in range(1, rows + 1):
#     spaces = " " * (rows - row)
#     stars = "*" * (2 * row - 1)
#     print(spaces + stars)
# # Two formulas run the whole pattern:
# #   spaces = rows - row       (shrinks as you go down)
# #   stars  = 2 * row - 1      (always odd: 1, 3, 5, 7, 9)





# #2) Print an inverted pyramid of stars with 5 rows.
# *********
#  *******
#   *****
#    ***
#     *
# for i in range(6):
#     for j in range(i):
#         print(" ", end="")
#     for k in range(5-i):
#         print("*", end="")
#     for l in range(4-i):
#         print("*", end="")
#     print()

    #or
    
# rows = 5
# for row in range(rows, 0, -1):
#     print(" " * (rows - row) + "*" * (2 * row - 1))



# #3) Print a number pyramid where each row counts up to the row number and the rows are centred.
#     1
#    1 2
#   1 2 3
#  1 2 3 4
# 1 2 3 4 5
# for i in range(1, 6):
#     line = " "*(5 - i)
#     for j in range(1, i+1):
#         line += f"{j} "
#     print(line)



# #4) Print an inverted number pyramid.
# # 1 2 3 4 5
# #  1 2 3 4
# #   1 2 3
# #    1 2
# #     1
# for i in range(1, 6):
#     line = " "*(i)
#     for j in range (1,6-i+1):
#         line += f"{j} "
#     print(line)
    

#5)Print a centred alphabet pyramid where each row starts at A.
#     A
#    A B
#   A B C
#  A B C D
# A B C D E
rows = 5
for i in range(1, rows + 1):
    line = " " * (rows - i)
    for j in range(i):
        line += chr(ord("A")+j) + " "
    print(line)