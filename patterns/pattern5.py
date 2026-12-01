# #1) Print a triangle where the numbers keep counting up continuously across rows, rather than restarting.
# count = 1
# for i in range(4):
#     for j in range(i+1):
#         print(count, end=" ")
#         count = count + 1
#     print()

# #2) Print a letter triangle where the letters run continuously across rows: A, then B C, then D E F.
# count = 0
# for i in range(4):
#     for j in range(i+1):
#         print(chr(ord("A")+count), end=" ")
#         count += 1
#     print()

# #3) Print a triangle of even numbers, where each row counts up in twos.
# for i in range(1,5):
#     for j in range(1,i+1):
#         print(j*2, end=" ")
#     print()

# #4) Print a triangle of odd numbers, where each row counts up in odds starting from 1. 
# for i in range(1,5):
#     for j in range(1,i+1):
#         print(j*2-1, end=" ")
#     print()

#5) Print a row of 10 stars with a space between each, using end rather than string repetition.
for i in range(1,11):
    print("*", end=" ")
    