class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        length = 0
        res = 0

        hashSet = set(nums)
        for n in hashSet:

            if (n - 1) not in hashSet:
                length = 1
                curr = n

                while curr + 1 in hashSet:
                    length += 1
                    curr += 1
            
                res = max(res, length)
    
        return res





        