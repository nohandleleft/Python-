class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        n = len(nums)
        nums.sort()
        res = max(target + 30000,30000 - target)
        ans = 2147483647
        for i in range(n - 2):
            if i == 0 or nums[i] != nums[i - 1]:
                l = i + 1
                r = n - 1
                while l < r:
                    s = nums[i] + nums[l] + nums[r]
                    if abs(s - target) < res:
                        res = abs(s - target)
                        ans = s
                    if s == target:
                        return ans
                    elif s < target:
                        l += 1
                    else:
                        r -= 1
        return ans
