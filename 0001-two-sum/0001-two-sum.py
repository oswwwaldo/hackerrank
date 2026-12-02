class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        for index, num in enumerate(nums):
            for i, n in enumerate(nums):
                if index != i and num + n == target:
                    return index, i
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna