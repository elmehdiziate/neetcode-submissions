class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        index1 = 0
        index2 = len(numbers)-1
        while index2> index1:
            r = numbers[index1]+numbers[index2]
            if r == target:
                return [index1+1, index2+1]
            if r>target:
                index2 -=1
            else:
                index1+=1
        