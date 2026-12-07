class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        occMap = dict()
        for n in nums:
            occMap[n] = occMap.get(n, 0) + 1

        bucket = [[] for i in range(len(nums) + 1)]

        for n, occ in occMap.items():
            bucket[occ].append(n)

        result = []
        for i in range(len(bucket) - 1, 0, -1):
            for n in bucket[i]:
                result.append(n)
                if len(result) == k:
                    return result