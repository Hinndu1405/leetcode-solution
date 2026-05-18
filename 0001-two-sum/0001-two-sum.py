class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Dictionary to store number: index
        num_map = {}

        # Iterate through the list once
        for i, num in enumerate(nums):
            complement = target - num

            # If the complement exists, return indices
            if complement in num_map:
                return [num_map[complement], i]

            # Otherwise, add current number and index to map
            num_map[num] = i

        # Return empty list if no solution (though problem guarantees one)
        return []
