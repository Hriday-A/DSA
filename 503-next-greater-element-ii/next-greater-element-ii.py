class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n= len(nums)
        res= [-1]*n
        st=[]
        for i in range(2 * n): 
            i=i%n
            while st and nums[i]>nums[st[-1]]:
                popped = st.pop()
                res[popped]= nums[i]
            st.append(i)

        return res
