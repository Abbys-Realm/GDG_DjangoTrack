def isPalindrome(x):
    if x<0:
        return False
    og = x
    reversed = 0
    while x>0:
        digit=x % 10
        reversed=reversed*10 + digit
        x = x // 10
    return og == reversed
print(isPalindrome(121))
print(isPalindrome(-121))