class Solution(object):
    def sortPermutation(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        flag = False
        mask = -1 # the bitwise mask to find the common bitsiwe operator between the misplaced elements 
        for i in range(n):
            if nums[i] != i: # if the element is misplaced 
                flag = True
                mask = mask & i # find the common bitwise with the misplaced elements 
        if not flag:# if after loop ends all elements in right position i.e array sorted return 0 else 
            return 0
        # after loop ends if not all elements in right position return the cummulative common bitwise in teh array 
        return mask 



