from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1      # Phase 1: count everything

        # Phase 2: sort the keys by their count, biggest first
        ordered = sorted(count, key=count.get, reverse=True)
        return ordered[:k]                      # take the first k
        