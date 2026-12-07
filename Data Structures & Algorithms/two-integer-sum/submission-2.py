class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # for i in range(len(nums)):
        #     for j in range(i, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i, j]

        numbersMap = dict()
        for i, n in enumerate(nums):
            targetDelta = target - n
            if targetDelta in numbersMap:
                return [numbersMap[targetDelta], i]
            
            numbersMap[n] = i
            