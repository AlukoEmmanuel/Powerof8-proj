def is_power_of_8(n):
   
    if n <= 0:
        return False
    
    
    if (n & (n - 1)) == 0:
        count = 0
        
      
        temp = n
        while temp > 1:
            temp >>= 1
            count += 1
            
       
        if count % 3 == 0:
            return True
            
    return False

try:
    num = int(input("Enter your number: "))
    
    if is_power_of_8(num):
        print(f"Yes, {num} is a power of 8")
    else:
        print(f"No, {num} is not a power of 8")
except ValueError:
    print("Please enter a valid integer.")