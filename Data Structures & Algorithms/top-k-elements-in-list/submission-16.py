class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        x = Counter(nums)
        return [
            num
            for num, _ in x.most_common(k)
        ]