# # Print a single row of 5 stars using a loop, so the output is *****.
# for i in range(0,5):
#     print("*", end="")
# print()

# # Print the same row of 5 stars without a loop, using string repetition.
# print("*"*5)

# # Print a 5x5 square of stars using nested loops.
# for i in range(5):
#     for j in range(5):
#         print("*", end="")
#     print()
    
# # Print the same 5x5 square using only one loop and string repetition.
# for i in range(5):
#     print("*"*5)
    
# Print a right-angled triangle that grows from 1 star to 5 stars.
for i in range(5):
    for j in range(i+1):
        print("*", end="")
    print()
    