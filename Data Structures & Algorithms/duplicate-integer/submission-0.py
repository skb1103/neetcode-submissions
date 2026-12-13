class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a = dict()
        for i in nums:
            if i in a.keys():
                a[i]=a[i]+1
            else:
                a[i]=1
        if len(a.keys())<len(nums):
            return True
        else:
            return False