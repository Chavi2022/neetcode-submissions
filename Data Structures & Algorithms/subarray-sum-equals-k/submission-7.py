class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixmap = {0:1}
        res=curSum=0
        for num in nums:
            curSum+=num
            diff=curSum-k

            res += prefixmap.get(diff,0)
            prefixmap[curSum] = 1 + prefixmap.get(curSum,0)
        return res