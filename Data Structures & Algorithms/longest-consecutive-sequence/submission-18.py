class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        numSet = set(nums)
        res = 0

        for num in numSet:
            # starting point
            if (num - 1) not in numSet:
                curr = num
                curr_length = 1
                while curr + 1 in numSet:
                    curr_length += 1
                    curr += 1

                res = max(res, curr_length)
        
        return res
                






        