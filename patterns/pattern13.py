#1) Ask for a word and print a triangle where each row repeats the word that many times.
# Enter the word:sai
# sai 
# sai sai 
# sai sai sai 
# sai sai sai sai 
# sai sai sai sai sai
word = input("Enter the word:")
for i in range(1,6):
    print((word + " ")*i)
    
    
    
#2)Ask for a name and print it as a right-angled triangle, revealing one more letter each row.
# A
# As
# Ash
# Asha
word = input("Enter the word:")
for i in range(1,len(word)+1):
    print(word[:i])



#3) Print an inverted name triangle, losing one letter from the end each row.
# Enter the word:python
# python
# pytho
# pyth
# pyt
# py
# p
word = input("Enter the word:")
for i in range(len(word),0,-1):
    print(word[:i])



#4) Print the printable ASCII codes 65 to 90 as a grid of 6 columns, showing each code and its letter.
# 65 = A  
# 66 = B  
# 67 = C  
# 68 = D  
# 69 = E  
# 70 = F  

# 71 = G  
# 72 = H  
# 73 = I  
# 74 = J  
# 75 = K  
# 76 = L  

# 77 = M  
# 78 = N  
# 79 = O  
# 80 = P  
# 81 = Q  
# 82 = R  

# 83 = S  
# 84 = T  
# 85 = U  
# 86 = V  
# 87 = W  
# 88 = X  

# 89 = Y  
# 90 = Z
# count = 0
for i in range(65,91):
    print(f"{i} = {chr(i)}", end="  ")
    count += 1
    if count%6 ==0:
        print()
    print()




#5) Print a simple month grid of 30 days, 7 columns wide, with the numbers right-aligned.
# Su Mo Tu We Th Fr Sa
#  1  2  3  4  5  6  7 
#  8  9 10 11 12 13 14 
# 15 16 17 18 19 20 21 
# 22 23 24 25 26 27 28 
# 29 30
print("Su Mo Tu We Th Fr Sa")
for i in range(1,31):
    print(f"{i:>2}", end=" ")
    if i%7==0:
        print()
print()
