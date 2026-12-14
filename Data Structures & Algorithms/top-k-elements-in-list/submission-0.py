class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        bucket = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            bucket[freq].append(num)

        results = []
        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                results.append(num)
                if len(results) == k:
                    return results
        return []

    def topKFrequent_sort(self, nums: List[int], k: int) -> List[int]:
        count = {}
        results = []
        for num in nums:
            count[num] = count.get(num, 0) + 1

        return sorted(count, key=count.get, reverse=True)[:k]