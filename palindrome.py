original_num = int(input("Enter an integer to check: "))
num = original_num
reversed_num = 0
while num > 0:
    last_digit = num % 10
    reversed_num = (reversed_num * 10) + last_digit
    num = num // 10
if original_num == reversed_num:
    print(f"{original_num} is a palindrome! ")
else:
    print(f"{original_num} is NOT a palindrome.")
