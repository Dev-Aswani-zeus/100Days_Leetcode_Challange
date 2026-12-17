
class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        left = [2] * n
        right = [2] * n
        left[0] = 1
        right[n-1] = 1
        for i in range(2, n):

            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1
        for i in range(n-3, -1, -1):

            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1
        answer = max(left[n-2], right[1]) + 1
        for i in range(1, n-1):
            diff = nums[i+1] - nums[i-1]
            if diff % 2 == 0:
                diff = diff // 2

                l = 1
                r = 1

                if i > 1 and nums[i-1] - nums[i-2] == diff:
                    l = left[i-1]

                if i < n-2 and nums[i+2] - nums[i+1] == diff:
                    r = right[i+1]

                answer = max(answer, l + r + 1)

            answer = max(answer, left[i-1] + 1)
            answer = max(answer, right[i+1] + 1)

        return answer
