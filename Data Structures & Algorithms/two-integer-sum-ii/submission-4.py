class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = 1
        for _ in range(len(numbers) * 2):
            if(numbers[i] + numbers[j]) < target:
                i += 1
                j += 1
            if(numbers[i] + numbers[j]) > target:
                i -= 1
            if(numbers[i] + numbers[j]) == target:
                return [i + 1, j + 1]

