class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        w1=len(word1)
        w2=len(word2)

        l=0
        r=0
        ans=[]
        while l<w1 and r<w2:
            ans.append(word1[l])
            l+=1
            ans.append(word2[r])
            r+=1

        while l<w1:
            ans.append(word1[l])
            l+=1

        while r<w2:
            ans.append(word2[r])
            r+=1

        return "".join(ans)
        



        