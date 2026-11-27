class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        cnt, m = 0, 0
        for n in nums:
            if n == 0:
                m = max(cnt, m)
                cnt = 0
            else:
                cnt += 1
            
        return max(cnt, m)