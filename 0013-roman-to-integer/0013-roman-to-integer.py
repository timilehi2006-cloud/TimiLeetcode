class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        mySet = { "I":1, "V":5, "X":10, "L":50, "C":100, "D":500, "M":1000}
        result = 0
        for i in range(len(s)):
            curr = mySet[s[i]]
            if i+1 < len(s):
                nextVal = mySet[s[i+1]]
            else:
                nextVal = 0
            if curr < nextVal:
                result -= curr 
            else:
                result += curr 
        return result 
        
            

                
        