class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        x = 0
        y = 0
        
        for i in range(len(nums)):
            remainder = target - nums[i]
            if remainder in nums[i+1:]:
                x = i
                break
        
        for i in range(x+1, len(nums)):
            r1 = remainder - nums[i]
            if r1==0:
                y = i
        return [x,y]