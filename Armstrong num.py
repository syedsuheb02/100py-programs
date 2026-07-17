def is_armstrong(number):
    num_str = str(number)
    d = len(num_str)
    total_sum = 0
    for digit_char in num_str:
        digit = int(digit_char)
        total_sum += digit ** d
    if total_sum == number:
        return True
    else:
        return False    
test_num = 153

if is_armstrong(test_num):
    print(f"{test_num} is an Armstrong number! ")
else:
    print(f"{test_num} is NOT an Armstrong number.")