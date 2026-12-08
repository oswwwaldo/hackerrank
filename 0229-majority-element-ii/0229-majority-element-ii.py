class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:

        limit: float = len(nums) / 3
        hashset: dict[int, int] = {}
        for num in nums:
            hashset[num] = hashset.get(num, 0) + 1

        return [ key for key, value in hashset.items() if value > limit ]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna