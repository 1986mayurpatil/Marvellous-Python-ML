from Validation import AcceptNumber

def ChkPalindrome(no):
    text = str(no)

    return text == text[::-1]


no = AcceptNumber()

if ChkPalindrome(no):
    print("Palindrome")
else:
    print("Not Palindrome")