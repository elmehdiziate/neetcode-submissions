class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x:x[0])
        print(intervals)
        result = []
        for l in intervals:
            if not result:
                result.append(l)
            else:
                l1 = result.pop()
                if (l1[0] <= l[0]) and (l[0] <= l1[1]) and (l[1]>= l1[0]):
                    result.append([min(l1[0], l[0]),max(l[1],l1[1])])
                else:
                    result.append(l1)
                    result.append(l)
        return result