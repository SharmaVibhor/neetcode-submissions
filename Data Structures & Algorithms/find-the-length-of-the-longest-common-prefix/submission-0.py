class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        prefix = set()
        res = 0
        
        for n in arr2:
            while n and n not in prefix:
                prefix.add(n)
                n = n//10
        
        for n in arr1:
            while n and n not in prefix:
                n = n//10
            
            if n:
                res = max(res,len(str(n)))
        
        return res
