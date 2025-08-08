# #CHECK LIST IF SORTED
# def is_sorted(lst):
#     asc, desc = True, True
#     for i in range(len(lst) - 1):
#         if lst[i] > lst[i + 1]:
#             asc = False

#     for i in range(len(lst) - 1):
#         if lst[i] < lst[i + 1]: 
#             desc = False
        
#     return asc or desc

# #test cases
# print(is_sorted([1, 2, 3, 4, 5]))
# print(is_sorted([5, 4, 3, 2, 1]))
# print(is_sorted([1, 1, 1]))
# print(is_sorted([1, 3, 1]))

#CONVERT BINARY NUMBERS TO DECIMAL
def binary_to_decimal(binary):
    decimal, i = 0, 0
    while(binary != 0):
        dec = binary % 10
        decimal = decimal + dec * pow(2, i)
        binary = binary//10
        i += 1
    return decimal

#test cases
print(binary_to_decimal(1011))
print(binary_to_decimal(1111))

# #LOVES ME LOVES ME NOT
# def phrase_loves_me_not(n):
#     phrases = []
#     for i in range(1, n+1):
#         if i % 2 != 0:
#             phrases.append("Loves me")
#         else:
#             phrases.append("Loves me not")

#     return ",".join(phrases)

# #test cases
# print(phrase_loves_me_not(5))
# print(phrase_loves_me_not(1))

# #TRIBONACCI SEQUENCE CHALLENGE
# def find_nth_tribonacci(n):
#      #base cases for n = 0, 1, 2
#      if n == 0:
#           return 0
#      elif n ==1 or n ==2:
#           return 1
#      #Initialize the first three terms of the Tribonacci sequence
#      a, b, c = 0, 1, 1
#      for i in range(3, n+1):
#           next_term = a + b + c
#           a, b, c = b, c, next_term
#      return c

# #test cases
# print(find_nth_tribonacci(10))

# #HIDE A CREDIT CARD NUMBER
# def mask_credit_card(card_number):
#     card = str(card_number)
#     return "*"*(len(card) - 4)+ (card[-4:])

# #test cases
# print(mask_credit_card("1234567"))

# #SPONGECASE
# def to_spongecase(text):
#     result = []
#     i = 0
#     for char in text:
#         if char.isalpha():
#             if i % 2 == 0:
#                 result.append(char.lower())
#             else:
#                 result.append(char.upper())
#             i += 1 #only increment on letters
#         else:
#             result.append(char) #keep punctuations/space/etc.
#     return "".join(result)

# #test case
# print(to_spongecase("Arnel Asingua!"))

# #CAESER ENCRYPTION
# def caeser_encryption(text, shift):
#     result = ""
#     for char in text:
#         if char.isalpha():
#             start = ord('A') if char.isupper() else ord('a')
#             shifted = (ord(char) - start + shift) % 26 + start
#             result += chr(shifted)
#         else:
#             result += char
#     return result

# #test cases
# print(caeser_encryption("ABC", 1))

#IS THE PRODUCT DIVISIBLE BY THE SUM?
# def is_product_divisible_by_sum(numbers):
#     if not numbers:
#         return False
    
#     product = 1
#     summation = 0

#     for num in numbers:
#         product *= num
#         summation += num

#     if summation ==  0:
#         return False
    
#     return product % summation == 0

# print(is_product_divisible_by_sum([1, 2, 3]))
# print(is_product_divisible_by_sum([2, 4]))