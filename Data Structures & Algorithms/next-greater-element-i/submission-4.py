class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:

        nextGreater = {}
        stack = []

        for n in nums2:
            while stack and stack[-1] < n:
                smaller = stack.pop()
                nextGreater[smaller] = n #
            
            stack.append(n)
        
        result = []

        for n in nums1:
            if n in nextGreater:
                result.append(nextGreater[n])
            else:
                result.append(-1)
        
        return result


                    



        