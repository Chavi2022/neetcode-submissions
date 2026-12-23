class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre,post=[0] * len(nums),[0]*len(nums)
        poster = 1
        for i in range(len(nums)-1,-1,-1):
            post[i] = poster
            poster *= nums[i]
        pres =1
        for i in range(len(nums)):
            pre[i] = pres
            pres*=nums[i]
        return [pre[i]* post[i] for i in range(len(nums))]
        
            