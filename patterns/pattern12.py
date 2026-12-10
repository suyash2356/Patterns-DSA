# 1) Print a progress bar at 0%, 25%, 50%, 75% and 100%, each 20 characters wide.
# Enter the value: 15
# [---------------]   0%
# [###------------]  25%
# [#######--------]  50%
# [###########----]  75%
# [###############] 100%
width = int(input("Enter the value: "))
for i in range(0, 101, 25):
    percent = i * width // 100
    bar = "#" * percent + "-" * (width - percent)
    print(f"[{bar}] {i:>3}%")
    
    
    
# 2) Ask for a rating out of 5 and print it as a star bar padded to 5 characters, plus a numeric label.
# Enter your rating (1-5):3
# [###--] 3/5
rating = int(input("Enter your rating (1-5):"))
if 1<=rating<=5:
    bar = "#" * rating + "-"* (5-rating)
    print(f"[{bar}] {rating}/5")
else:
    print("Rating must be from 1 to 5")
    
    
    
#3) Print a right-aligned number triangle where each row counts up to the row number.
#         1
#       1 2
#     1 2 3
#   1 2 3 4
# 1 2 3 4 5
rows = 5
for i in range(1, rows + 1):
    space = "  " * (rows - i)
    for j in range(1, i + 1):
        space += f"{j} "
    print(space.rstrip())
    

    
#4) Print a diamond made of numbers, where each row shows its own row number repeated.
#     1
#    222
#   33333
#  4444444
# 555555555
#  4444444
#   33333
#    222
#     1
rows = 5
for i in range(1,rows+1):
    print(" "*(rows-i)+ str(i)*(2*i-1))
for i in range(rows-1, 0, -1):
    print(" "*(rows-i) + str(i)*(2*i-1))
    
    
    
#5) Ask the user for a pyramid height, reject anything below 1 or above 20, and print the pyramid only when the height is sensible.
# Enter the height of pyramid:9
#         *
#        ***
#       *****
#      *******
#     *********
#    ***********
#   *************
#  ***************
# *****************
height = int(input("Enter the height of pyramid:"))
if (height>1 or height<=20):
    for i in range(1, height+1):
        print(" "*(height-i)+ "*"*(2*i-1))
else:
    print("Please enter value between 1 to 20")
