class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}

        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        desc_sort = sorted(count, key=count.get, reverse=True)
        top_k = desc_sort[:k]
        return top_k
