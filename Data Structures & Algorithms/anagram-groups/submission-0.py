class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dicts={}
        for gram in strs:
            key=tuple(sorted(gram))
            if key in dicts:
                dicts[key].append(gram)
            else :
                dicts[key]=[]
                dicts[key].append(gram)
        return list(dicts.values())