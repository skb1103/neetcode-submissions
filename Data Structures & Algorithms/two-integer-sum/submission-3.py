class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = dict()

        for i in range(len(nums)):
            remainder = target - nums[i]
            if remainder not in d.keys():
                d[nums[i]]=i
            else:
                return [d[remainder],i]

        
        # for i in nums:
        #     remainder = target - i
        #     if remainder in d.keys():
        #         y = d[i]
        #         x = d[remainder]
        
        return [x,y]