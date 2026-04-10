# LEETCODE QUESTION NO 9

# Give an integer x, return x if x is palindrom and false otherwise

# example 1= x=121 -> output = true
# example 2 = x= 10 -> output = false

class soln(object):
    
    def palindrom(self, x):
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        result = 0
        while x > result:
            result = result * 10 + x % 10
            x = x // 10
        
        return x == result or x == result // 10
    
    
    
    
    # Time complexity = o(log10n) where n is the input number
    # space complexity = o(1) as we are using constant space to store the result
    