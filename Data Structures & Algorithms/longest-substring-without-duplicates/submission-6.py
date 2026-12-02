class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        left = 0
        right = 0
        se = set()
        max_l = 0
        while right < len(s):
            while s[right] in se:
                se.remove(s[left])
                left+=1
            se.add(s[right])
            
            max_l = max(max_l, len(se))

            right+=1
        return max_l
