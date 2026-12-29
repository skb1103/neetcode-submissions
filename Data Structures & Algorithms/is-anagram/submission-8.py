class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        
        # return sorted(s) == sorted(t)
        s = s.lower()
        t = t.lower()

        alp = 'abcdefghijklmnopqrstuvwxyz'

        alp_dict = {}

        for c in alp:
            alp_dict[c] = 0

        for c in s:
            alp_dict[c] = alp_dict[c] + 1

        for c in t:
            if alp_dict[c]==0:
                return False
            else:
                alp_dict[c] = alp_dict[c]-1

        if sum(alp_dict.values())==0:
            return True
        else:
            return False

        
        
        # for c in s:
        #     if t.find(c)!=-1:
        #         return False
        
        # return True
            