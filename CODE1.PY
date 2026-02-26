# Multiplication Table Generator
# This program generates the multiplication table for a given number.
# x = int(input("Enter a number: "))
# i = 1
# while i < 11 :
#     print(f"{x} x {i} = {x * i}")
#     i += 1


    # i = 1
# while i < 100:
#     if i % 2 != 0 and i % 3 != 0 and i % 5 != 0:
#         i += 1
#         continue
#     print(i)
#     i += 1





# This program generates the multiplication table for a given number.

#for loop version
# s = 'shubham'
# for char in s:
#     print(char)





# word ='Tumhara diya hua code infinite loop mein chala jayega, kyunki continue statement ke baad i ko increment nahi kiya ja raha hai — continue ke baad agli iteration start ho jati hai bina i badhaye, isliye loop kabhi terminate nahi hota.' 
# count = 0
# for char in word:
#     if char == 'i':
#         count += 1
# print(f"The character 'i' appears {count} times in the given word.")





# word ='Tumhara diya hua code infinite loop mein chala jayega, kyunki continue statement ke baad i ko increment nahi kiya ja raha hai — continue ke baad agli iteration start ho jati hai bina i badhaye, isliye loop kabhi terminate nahi hota.' 
# count = 0
# for char in word:
#     if char == 'i' or char == 'a' or char == 'e' or char == 'o' or char == 'u':
#         count += 1
# print(f"The character 'vowel' appears {count} times in the given word.")





#sum n number
# n = int(input("Enter a number: "))
# sum = 0
# for i in range(1, n+1):
#     sum += i
# print(f"The sum of first {n} numbers is {sum}")





#function definition and call
# def sum(a,b):
#     return a + b

# result = sum(int(input()), int(input()))
# print(result)





#avg function
# def avg(num1, num2, num3):
#     return (num1 + num2 + num3) / 3
# result = avg(int(input()), int(input()), int(input()))
# print(result)




#lamda function
# sum = lambda a, b: a + b
# result = sum(int(input()), int(input()))
# print(result)

# mul = lambda a, b: a * b
# result = mul(int(input()), int(input()))
# print(result)




# factorial = 1
# n = int(input("Enter a number: "))
# for i in range(1,n+1):
#     factorial = factorial * i
# print(f"The factorial of {n} is {factorial}")
# s = str(factorial)
# count = 0
# for char in (s):
#         count += 1
# print(f"The number of trailing zeroes in factorial of {n} is {count}")





# #zeroes count in string
# factorial = 1
# n = int(input("Enter a number: "))
# for i in range(1, n + 1):
#     factorial *= i
# print(f"The factorial of {n} is {factorial}")

# def count_trailing_zeroes(num):
#     count = 0
#     i = 5
#     while num // i >= 1:
#         count += num // i
#         i *= 5
#     return count

# zeroes = count_trailing_zeroes(n)
# print(f"Number of trailing zeroes in factorial of {n} is {zeroes}")




#power function
# a = int(input("Enter a number: "))
# n = int(input("Enter the power: "))
# print(f"{a} raised to the power {n} is {a ** n}")