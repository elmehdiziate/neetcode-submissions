class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l = len(nums)
        prefix = l*[1]
        suffix = l*[1]
        number = 1
        result = []
        for i in range(l):
            prefix[i] = prefix[i]*number
            number = number*nums[i]
        number = 1
        for i in range(l-1, -1, -1):
            suffix[i] = suffix[i]*number
            number = number*nums[i]
        for i in range(l):
            result.append(prefix[i]*suffix[i])

        return result
            




            


