class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        scan = {}
        n = len(nums)
        for i in range(0,n):
            compliment= target-nums[i]
            if compliment in scan :
                return[scan[compliment],i]
            scan[nums[i]]=i