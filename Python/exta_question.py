def is_palindrome(n):
    
    if n < 0:
        return False
        
    # Numbers ending in 0 are not palindromes unless the number itself is 0
    if n % 10 == 0 and n != 0:
        return False

    original = n
    reversed_num = 0
    
    # Mathematically reverse the integer
    while n > 0:
        last_digit = n % 10
        reversed_num = (reversed_num * 10) + last_digit
        n //= 10  # Integer division to remove the last digit
        
    # Check if the reversed number matches the original
    return original == reversed_num

def main():
    # Read a single integer from standard input
    try:
        user_input = input().strip()
        if not user_input:
            return
            
        n = int(user_input)
        
        # Verify palindrome status and print match output format
        if is_palindrome(n):
            print("Palindrome")
        else:
            print("Not Palindrome")
    except ValueError:
        print("Not Palindrome")

if __name__ == "__main__":
    main()



