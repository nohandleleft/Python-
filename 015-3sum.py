class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        nums.sort()
        res = list()
        for i in range(n):
            if i == 0 or nums[i] != nums[i - 1]:
                k = n - 1
                for j in range(i + 1,n):
                    if j == i + 1 or nums[j] != nums[j - 1]:
                        while k > j and nums[i] + nums[j] + nums[k] > 0:
                            k -= 1
                        if k > j and nums[i] + nums[j] + nums[k] == 0:
                            res.append([nums[i],nums[j],nums[k]])
        return res
