class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        if k==1:
            return nums
        
        res = []
        cur = 0

        for i in range(1,len(nums)):
            if nums[i]-nums[i-1]==1:
                if i - cur == k-1:
                    res.append(nums[i])
                    cur+=1
            else:
                while cur < i:
                    res.append(-1)
                    cur+=1
        
        return res[:len(nums)-k+1]


        
