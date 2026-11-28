class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxsub = nums[0]
        csum = 0
        for n in nums:
            if csum < 0:
                csum = 0
            csum += n
            maxsub = max(maxsub, csum)
        return maxsub