class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups={}
        for word in strs:
            counts=[0]*26
            for ch in word:
                counts[ord(ch)-ord('a')]+=1
            key=tuple(counts)
            if key not in groups:
                groups[key]=[]
            groups[key].append(word)
        return list(groups.values())
        