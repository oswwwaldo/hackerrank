class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        pairs: tuple[int, int] = sorted(enumerate(nums), key=lambda item: item[1])
        
        l: int
        r: int
        l, r = 0, len(pairs) - 1

        while l < r:
            left_idx: int
            left_val: int
            right_idx: int
            right_val: int

            left_idx, left_val = pairs[l]
            right_idx, right_val = pairs[r]
            sum: int = left_val + right_val

            print(sum, left_val, right_val, l, r)
            if sum > target:
                r -= 1
            elif sum < target:
                l += 1  
            elif sum == target:
                return [left_idx, right_idx]
        
        return []

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna