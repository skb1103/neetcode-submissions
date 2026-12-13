class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = dict()

        for key,val in enumerate(nums):
            remainder = target - val
            if remainder not in d.keys():
                d[val]=key
            else:
                return [d[remainder],key]

        
        # for i in nums:
        #     remainder = target - i
        #     if remainder in d.keys():
        #         y = d[i]
        #         x = d[remainder]
        
        return [x,y]