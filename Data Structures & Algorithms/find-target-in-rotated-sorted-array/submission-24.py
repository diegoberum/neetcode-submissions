class Solution:
    def search(self, nums: List[int], target: int) -> int:

        lo, hi = 0, len(nums) - 1

        while lo <= hi:

            mid = (lo + hi) // 2

            if nums[mid] == target:
                return mid

            # left sorted portion
            if nums[mid] <= nums[hi]: 
                # search right array
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else: 
                    hi = mid - 1 
               
            elif nums[lo] <= nums[mid]:
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1       
        return -1




        