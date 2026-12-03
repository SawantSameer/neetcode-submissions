class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs.sort()
        sorted_strs = []

        for word in strs:
            sorted_strs.append("".join(sorted(word)))
        #return sorted_strs
        mapp = {}
        
        for i,schar in enumerate(sorted_strs):
            if schar in mapp:
                mapp[schar].append(strs[i])
            else:
                mapp[schar] = [strs[i]] 

        res = list(mapp.values())
        return res
        