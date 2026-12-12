class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        if n == 1:
            return
        pos = -1
        for i in range(n - 2,-1,-1):
            if nums[i] < nums[i + 1]:
                pos = i
                break
        if pos >= 0:
            for i in range(n - 1,pos,-1):
                if nums[i] > nums[pos]:
                    t = nums[i]
                    nums[i] = nums[pos]
                    nums[pos] = t
                    break
        for i in range(pos + 1,(n + pos >> 1) + 1):
            t = nums[i]
            nums[i] = nums[n + pos - i]
            nums[n + pos - i] = t
        return
