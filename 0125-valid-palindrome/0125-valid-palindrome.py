class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = ''.join(ch for ch in s.lower() if ch.isalnum())
        n=len(s)
        l=0
        r=n-1
        while l<=n/2 and r>=n/2:
            if s[l]!=s[r]:
                return False
            l+=1
            r-=1
        return True

        