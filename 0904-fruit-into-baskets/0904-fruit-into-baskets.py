class Solution(object):
    def totalFruit(self, fruits):
        k=2
        l=0
        r=0
        maxlen=0
        mpp={}
        n=len(fruits)
        while r<n:
            mpp[fruits[r]]=mpp.get(fruits[r],0)+1
            if len(mpp)>k:
                while len(mpp)>k:
                    mpp[fruits[l]]-=1
                    if mpp[fruits[l]]==0:
                        del mpp[fruits[l]]
                    l+=1
            if len(mpp)<=k:
                maxlen=max(maxlen,r-l+1)
            r+=1
        return maxlen
