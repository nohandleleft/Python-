class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        res = list()
        px = -1
        py = n
        l = 0
        r = n - 1
        while l <= r:
            mid = l + r >> 1
            if nums[mid] < target:
                px = mid
                l = mid + 1
            else:
                r = mid - 1
        l = 0
        r = n - 1
        while l <= r:
            mid = l + r >> 1
            if nums[mid] > target:
                py = mid
                r = mid - 1
            else:
                l = mid + 1
        if px + 1 < n and nums[px + 1] == target:
            px += 1
        else:
            px = -1
        if py - 1 >= 0 and nums[py - 1] == target:
            py -= 1
        else:
            py = -1
        res.append(px)
        res.append(py)
        return res
