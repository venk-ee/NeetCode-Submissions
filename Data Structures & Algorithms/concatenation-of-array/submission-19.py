class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n=len(nums)
        res=[0]*2*n
        for i,a in enumerate(nums):
            res[i]=res[i+n]=a

        return res
            
        