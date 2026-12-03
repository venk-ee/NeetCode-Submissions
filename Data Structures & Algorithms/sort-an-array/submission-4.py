class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        return self._merge_sort(nums,0,len(nums)-1)
    
    def _sort(self,arr,l,m,r):
        left_arr,right_arr=arr[l:m+1],arr[m+1:r+1]
        i,j,k=l,0,0

        while j<len(left_arr) and k<len(right_arr):
            if left_arr[j]<right_arr[k]:
                arr[i]=left_arr[j]
                j+=1
            else:
                arr[i]=right_arr[k]
                k+=1

            
            i+=1
        
        while j<len(left_arr):
            arr[i]=left_arr[j]
            j+=1
            i+=1

        while k<len(right_arr):
            arr[i]=right_arr[k]
            k+=1
            i+=1
        


        




    
    def _merge_sort(self,arr,l,r):
        if l>=r:
            return arr
        
        m=(l+r)//2

        self._merge_sort(arr,l,m)
        self._merge_sort(arr,m+1,r)
        
        self._sort(arr,l,m,r)
    
        return arr