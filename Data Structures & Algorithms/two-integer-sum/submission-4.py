class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapp = {}
        for i in range(len(nums)):
            num = nums[i]
            tval = target - num
            if tval in mapp:
                return [mapp[tval],i]
            mapp[num] = i
        return []