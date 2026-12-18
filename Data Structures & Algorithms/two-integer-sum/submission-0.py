class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen : dict[int, int] = {}
        for i, num in enumerate(nums):
            remaining : int = target - num
            if remaining in seen:
                return [seen[remaining], i]
            seen[num] = i

        