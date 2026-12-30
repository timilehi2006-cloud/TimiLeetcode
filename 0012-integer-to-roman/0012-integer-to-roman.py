class Solution:
    def intToRoman(self, num: int) -> str:
        # using a hasset i.e a dict in using keyvalue pairs 
        mySet = {1000:"M", 900:"CM", 500:"D", 400:"CD", 100:"C", 90:"XC", 50:"L", 40:"XL", 10:"X", 9:"IX", 5:"V", 4:"IV", 1:"I"}
        # returning a string use an empty string 
        Roman = ""
        for key,value in mySet.items():
            while num >= key:
                Roman += value
                num -= key
        return Roman 
        