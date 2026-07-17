N = int(input("Enter the Fibonacci position (N) to calculate: "))

if N < 0:
    print("Please enter a non-negative integer.")
elif N == 0:
    result = 0
elif N == 1:
    result = 1
else:
    prev2 = 0
    prev1 = 1
    
    for i in range(2, N + 1):
        current = prev1 + prev2
        
        prev2 = prev1
        prev1 = current
        
    result = prev1
if N >= 0:
    print(f"The {N}-th Fibonacci number is: {result}")