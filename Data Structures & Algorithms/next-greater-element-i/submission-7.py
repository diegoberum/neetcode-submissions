class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:

        stack = []
        hashmap = {}

        for n in nums2:

            while stack and stack[-1] < n:
                smallest = stack.pop()
                hashmap[smallest] = n
            stack.append(n)
        
        res = []
        for n in nums1:
            if n in hashmap:
                res.append(hashmap[n])
            
            else:
                res.append(-1)
        return res
            


        