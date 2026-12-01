#1) Print a right-angled triangle that grows from 1 star to 5 stars, without nested loops.
# for i in range(6):
#     print("*" * i)
    
    
    
#2) Print a shrinking right-angled triangle, from 5 stars down to 1.
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*", end="")
#     print()
    
# for i in range(5,0,-1):
#     print("*"*i)



#3) Print the numbers 1 to 5 across a single line, separated by spaces.
# for i in range(6):
#     print(i, end=" ")
    

#4) Print a 5x5 square where every row reads 1 2 3 4 5.
# for i in range(1,6):
#     for j in range(1,6):
#         print(j, end=" ")
#     print()


#5) Print a 5x5 square where every row repeats its own row number.
for i in range(1,6):
    for j in range(1,6):
        print(i, end=" ")
    print()