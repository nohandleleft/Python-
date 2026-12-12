class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        n = len(nums)
        nums.sort()
        res = list()
        for i in range(n):
            if i == 0 or nums[i] != nums[i - 1]:
                for j in range(i + 1,n):
                    if j == i + 1 or nums[j] != nums[j - 1]:
                        l = n - 1
                        for k in range(j + 1,n):
                            if k == j + 1 or nums[k] != nums[k - 1]:
                                while l > k and nums[i] + nums[j] + nums[k] + nums[l] > target:
                                    l -= 1
                                if l > k and nums[i] + nums[j] + nums[k] + nums[l] == target:
                                    res.append([nums[i],nums[j],nums[k],nums[l]])
        return res
