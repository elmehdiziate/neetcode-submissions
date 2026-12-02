class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hs =  {}
        for i,n in enumerate(nums):
            c = target - n
            if c in hs:
                return [hs[c],i]
            else:
                hs[n] = i
                
            