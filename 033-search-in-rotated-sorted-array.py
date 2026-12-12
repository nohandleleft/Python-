class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        if nums[0] <= nums[n - 1]:
            l = 0
            r = n - 1
            while l <= r:
                mid = l + r >> 1
                if nums[mid] == target:
                    return mid
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    r = mid - 1
        else:
            l = 0
            r = n - 1
            while r - l > 1:
                mid = l + r >> 1
                if nums[l] <= nums[mid]:
                    l = mid
                else:
                    r = mid
            x = l
            if target >= nums[0]:
                l = 0
                r = x
                while l <= r:
                    mid = l + r >> 1
                    if nums[mid] == target:
                        return mid
                    elif nums[mid] < target:
                        l = mid + 1
                    else:
                        r = mid - 1
            elif target <= nums[n - 1]:
                l = x + 1
                r = n - 1
                while l <= r:
                    mid = l + r >> 1
                    if nums[mid] == target:
                        return mid
                    elif nums[mid] < target:
                        l = mid + 1
                    else:
                        r = mid - 1
        return -1
