class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        w1,w2=0,0
        ans=[]
        while w1<len(word1) and w2<len(word2):
            ans.append(word1[w1])
            w1+=1
            ans.append(word2[w2])
            w2+=1

        
        while w1<len(word1) :
            ans.append(word1[w1])
            w1+=1
        
        while w2<len(word2):
            ans.append(word2[w2])
            w2+=1
            
    
        return "".join(ans)

        
        