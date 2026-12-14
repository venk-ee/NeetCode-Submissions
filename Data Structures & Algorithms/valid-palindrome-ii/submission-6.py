class Solution:
    def validPalindrome(self, s: str) -> bool:
        i=0
        n=len(s)-1

        while i<n:
            if s[i]!=s[n]:
                left_shift=s[i+1:n+1]
                right_shift=s[i:n]
                return left_shift==left_shift[::-1] or right_shift==right_shift[::-1]

            i+=1
            n-=1
        
        return True