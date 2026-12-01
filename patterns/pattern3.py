# #1) Print a growing number triangle where each row counts up from 1.
# for i in range(1,6,1):
#     for j in range(i):
#         print(j+1, end=" ")
#     print()
    
# #2) Print a growing triangle where each row repeats its own row number.
# for i in range(1,6):
#     for j in range(i):
#         print(i, end=" ")
#     print()

# #3) Print a shrinking number triangle, starting with 1 2 3 4 5 and losing the last number each row.
# for i in range(5,0,-1):
#     for j in range(i):
#         print(j+1, end=" ")
#     print()

# #4) Print the letters A to E across one line, using chr() and ord().
# for i in range(5):
#     print(chr(ord("A")+i), end=" ")

    
#5) Print a growing letter triangle where every row starts again at A.
for i in range(5):
    for j in range(i+1):
        print(chr(ord("A")+j), end=" ")
    print()