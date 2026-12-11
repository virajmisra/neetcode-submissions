class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)

        buckets = []
        for i in range(len(nums)+1):
            buckets.append([])
        
        for num in counts:
            freq = counts[num]
            buckets[freq].append(num)
        
        res = []
        for i in range(len(buckets)-1,-1,-1):
            while len(res) < k and buckets[i]:
                res.append(buckets[i].pop())
        return res
                
            