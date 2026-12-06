class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        scan=set()
        for i in nums:
            
            if i in scan:
                return True
            scan.add(i)
            
        return False
        