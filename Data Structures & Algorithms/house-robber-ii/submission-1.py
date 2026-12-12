class Solution:
    def helperfn(self, nums, st, end):
        dp = {}

        dp[0] = nums[st]

        if st == end:
            return dp[0]

        dp[1] = max(nums[st], nums[st+1])

        for i in range(2, end-st+1):
            dp[i] = max(dp[i-1], dp[i-2] + nums[st+i])

        return dp[end-st]

    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]

        return max(
            self.helperfn(nums, 0, n-2),
            self.helperfn(nums, 1, n-1)
        )
        