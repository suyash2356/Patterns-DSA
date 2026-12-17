#1) Build a Pattern Menu. Offer pyramid, inverted pyramid, diamond and hollow square; ask for a size; then print the chosen pattern
# Press 1 to print pyramid
# Press 2 to print inverted pyramid
# Press 3 to print diamond
# Press 4 to print hollow square
# Enter your choice:1
# Enter the size of pattern:5
#         * 
#       * * * 
#     * * * * * 
#   * * * * * * * 
# * * * * * * * * *
print("Press 1 to print pyramid")
print("Press 2 to print inverted pyramid")
print("Press 3 to print diamond")
print("Press 4 to print hollow square")
choice = int(input("Enter your choice:"))
rows = int(input("Enter the size of pattern:"))
if(choice==1):
    for i in range(1,rows+1):
        print("  "*(rows-i)+"* "*(2*i-1))
elif(choice==2):
    for i in range(rows,0,-1):
        print("  "*(rows-i)+"* "*(2*i-1))
elif(choice==3):
    for i in range(1,rows+1):
        print("  "*(rows-i)+"* "*(2*i-1))
    for i in range(rows-1,0,-1):
        print("  "*(rows-i)+"* "*(2*i-1))
elif(choice==4):
    for i in range(1,rows+1):
        for j in range(1,rows+1):
            if(i==1 or i==rows or j==1 or j==rows):
                print("*", end="")
            else:
                print(" ", end="")
        print()
else:
    print("Please enter valid input between 1-4")
    

#2) Build a Custom Pyramid Builder. Ask for the height, the character to use, and whether it should be hollow, then print accordingly
# Press 1 to print filled pyramid
# Press 2 to print hollow pyramid
# Enter your choice:2
# Enter the char you want to use to build pyramid:*
# Enter the height of pyramid:3
#     * 
#   *   * 
# * * * * * 
print("Press 1 to print filled pyramid")
print("Press 2 to print hollow pyramid")
choice = int(input("Enter your choice:"))
char = input("Enter the char you want to use to build pyramid:")
rows = int(input("Enter the height of pyramid:"))
if (choice==1):
    for i in range(1,rows+1):
        print("  "*(rows-i)+f"{char} "*(2*i-1))
elif(choice==2):
    for i in range(1,rows+1):
        for j in range(rows,i,-1):
            print("  ",end="")
        for k in range(1,2*i):
            if(k==1 or k==i*2-1 or i==rows or i==1):
                print(f"{char} ", end="")
            else:
                print("  ", end="")
        print()
else:
    print("Enter valid choice.")
    

#3) Build a Diamond Generator that asks for a size and character and prints a solid diamond, then a hollow one, labelled
# Press 1 to print filled diamond
# Press 2 to print hollow diamond
# Enter your choice:1
# Enter the char you want to use to build diamond:#
# Enter the height of diamond:3
#     # 
#   # # # 
# # # # # # 
#   # # # 
#     # 
print("Press 1 to print filled diamond")
print("Press 2 to print hollow diamond")
choice = int(input("Enter your choice:"))
char = input("Enter the char you want to use to build diamond:")
rows = int(input("Enter the height of diamond:"))
if (choice==1):
    for i in range(1,rows+1):
        print("  "*(rows-i)+f"{char} "*(2*i-1))
    for i in range(rows-1,0,-1):
        print("  "*(rows-i)+f"{char} "*(2*i-1))
elif(choice==2):
    for i in range(1,rows+1):
        for j in range(rows,i,-1):
            print("  ",end="")
        for k in range(1,2*i):
            if(k==1 or k==i*2-1 or i==1):
                print(f"{char} ", end="")
            else:
                print("  ", end="")
        print()
    for i in range(rows-1,0,-1):
        for j in range(rows-i):
            print("  ",end="")
        for k in range(1,2*i):
            if(k==1 or k==2*i-1 or i==1):
                print(f"{char} ", end="")
            else:
                print("  ", end="")
        print()
else:
    print("Enter valid choice.")
    
    
#4) Build a Bar Chart Generator. Ask how many bars, then collect a label and a value for each and print a scaled chart with the values shown.
# Enter total number of bar:2
# Enter the label for bar 1: mango
# Enter the value for mango: 10
# Enter the label for bar 2: apple 
# Enter the value for apple: 9

# ----- BAR CHART -----
# mango      | ********** (10)
# apple      | ********* (9)
# Max value: 10
bars = int(input("Enter total number of bar:"))
values = []
labels = []
for i in range(bars):
    label = input(f"Enter the label for bar {i+1}: ")
    value = int(input(f"Enter the value for {label}: "))

    labels.append(label)
    values.append(value)
print("\n----- BAR CHART -----")
for i in range(bars):
    print(f"{labels[i]:10} | {'*' * values[i]} ({values[i]})")
print("Max value:", max(values))
    
    
    
#5) Build a Calendar Grid. Ask for the number of days in the month and which weekday it starts on (0 = Monday), then print a proper calendar grid
# Enter the number of days in month:31
# Enter which week day it start Mon-Sun (0-6):1
# Mo Tu We Th Fr Sa Su
#     1  2  3  4  5  6 
#  7  8  9 10 11 12 13 
# 14 15 16 17 18 19 20 
# 21 22 23 24 25 26 27 
# 28 29 30 31 
days = int(input("Enter the number of days in month:"))
day = int(input("Enter which week day it start Mon-Sun (0-6):"))
print("Mo Tu We Th Fr Sa Su")
column = 0
for i in range(day):
    print("   ", end="")
    column += 1
for i in range(1,days+1):
    print(f"{i:>2} ",end="")
    column += 1
    if column % 7 == 0:
        print()
print()