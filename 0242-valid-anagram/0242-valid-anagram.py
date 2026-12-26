class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        counts =[0]*26
        for ch in s:
            counts[ord(ch)-ord('a')]+=1
        for ch in t :
            i=ord(ch)-ord('a')
            if counts[i]==0:
                return False
            counts[i]-=1
        for c in counts:            # sab 0 hain ya nahi
            if c != 0:
                return False   
        return True