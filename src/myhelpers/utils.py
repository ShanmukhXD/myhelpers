def isPrime(a):
    c = 0
    for i in range(1, a+1):
        if a % i == 0:
            c+=1
    return c == 2
def isPalindrome(s):
    return s == s[::-1]