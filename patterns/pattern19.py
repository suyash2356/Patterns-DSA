#1) Build a Chessboard Renderer. Ask for a size and print a board with alternating squares and file/rank labels.
# Enter the size of chessboard: 5
# 5 []    []    [] 
# 4    []    []    
# 3 []    []    [] 
# 2    []    []    
# 1 []    []    [] 
#   a  b  c  d  e  
size = int(input("Enter the size of chessboard: "))
for i in range(size):
    print(f"{size-i} ", end="")
    for j in range(size):
        if (i + j) % 2 == 0:
            print("[] ", end="")
        else:
            print("   ", end="")
    print()
print("  ", end="")
for i in range(size):
    print(chr(ord('a') + i) + "  ", end="")
    
    
#2) Build a Text Framer. Ask for three lines of text and print them inside a box wide enough for the longest line, with everything centred.
# Enter 1 text:python
# Enter 2 text:i love python
# Enter 3 text:print pattern
# +---------------+
# |     python    |
# | i love python |
# | print pattern |
# +---------------+
text = []
for i in range(3):
    text.append(input(f"Enter {i+1} text:"))
max_text = max(len(text[0]), len(text[1]), len(text[2]))
print("+" + "-" * (max_text+2) + "+")
for i in range(3):
    print("| "+ text[i].center(max_text) + " |")
print("+" + "-" * (max_text+2) + "+")


#3) Build a Pascal's Triangle Generator. Ask for the number of rows and print it centred with aligned columns.
# Enter the size of pascal triangle:5
#         1
#       1   1
#     1   2   1
#   1   3   3   1
# 1   4   6   4   1
rows = int(input("Enter the size of pascal triangle:"))
for i in range(rows):
    value = 1
    line = ""
    for j in range(i+1):
        line += f"{value:<4}"
        value = value * (i - j) // (j + 1)
    print(" " * (2*(rows-i-1)) +line.strip())


#4) Build a Times Table Poster. Ask for a number and print its table from 1 to 12 inside a decorated box.
# Enter the number to print table:5
# +======================+
# |      TABLE OF 5      |
# +======================+
# |      5 * 1 = 5       |
# |      5 * 2 = 10      |
# |      5 * 3 = 15      |
# |      5 * 4 = 20      |
# |      5 * 5 = 25      |
# |      5 * 6 = 30      |
# |      5 * 7 = 35      |
# |      5 * 8 = 40      |
# |      5 * 9 = 45      |
# |     5 * 10 = 50      |
# |     5 * 11 = 55      |
# |     5 * 12 = 60      |
# +======================+
num = int(input("Enter the number to print table:"))
width=22
print("+"+"="*width+"+")
print("|" + f"TABLE OF {num}".center(width) + "|")
print("+" + "=" * width + "+")
for i in range(1,13):
    row = f"{num} * {i} = {num*i}"
    print("|"+ row.center(width)+"|")
print("+"+"="*width+"+")


#5) Build a Loading Bar Sequence. Print a 30-wide progress bar at every 10% step, showing the percentage and a filled/empty split.
# [>                             ]   0%
# [===>                          ]  10%
# [======>                       ]  20%
# [=========>                    ]  30%
# [============>                 ]  40%
# [===============>              ]  50%
# [==================>           ]  60%
# [=====================>        ]  70%
# [========================>     ]  80%
# [===========================>  ]  90%
# [==============================] 100%
width = 30
for i in range(0,101,10):
    filled = i * width // 100
    bar = "="*filled
    if filled<width:
        bar += ">"
        bar += " "*(width - filled - 1)
    print(f"[{bar}] {i:>3}%")