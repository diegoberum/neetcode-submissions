class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prefix, suffix = 1, 1
        n = len(nums)
        res = [1] * n

        # going to do left -> right pass
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]
            
        
        # right -> left pass
        for i in range(n - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]

        return res


        