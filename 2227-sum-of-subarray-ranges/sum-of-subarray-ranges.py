class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        Sum = 0 
        for i in range(len(nums)) :
            mini = nums[i]
            maxi = nums[i]
            for j in range(i+1,len(nums)) :
                mini = min(mini, nums[j])
                maxi = max(maxi, nums[j])
                Sum += maxi - mini
            
        return Sum