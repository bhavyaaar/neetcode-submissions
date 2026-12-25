class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        # creating a seen hashmap where the index is the according index in the original array and the actual number is stored as 
        seen = {}
        
        for i, num in enumerate(nums):
            val = target - num
            if val in seen:
                return [seen[val], i]
            else:
                seen[num] = i


