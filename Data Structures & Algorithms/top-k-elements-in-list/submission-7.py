class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict
        count = defaultdict(int)
        for num in nums:
            count[num] += 1
        buckets = [[] for _ in range(len(nums) + 1)]
        for key in count:
            buckets[count[key]].append(key)
        res = []
        for i in range(len(buckets) - 1, -1, -1):
            for n in buckets[i]:
                res.append(n)
                if len(res) == k:
                    return res