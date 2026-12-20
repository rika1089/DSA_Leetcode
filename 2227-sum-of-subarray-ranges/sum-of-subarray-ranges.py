class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        Sum = 0 
        for i in range(len(nums)) :
            mini = nums[i]
            maxi = nums[i]
            for j in range(i+1,len(nums)) :
                if mini > nums[j] :
                    mini = nums[j]
                if maxi < nums[j] :
                    maxi = nums[j]
                
                Sum += maxi - mini
            
        return Sum