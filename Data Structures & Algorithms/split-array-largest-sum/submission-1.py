class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
            left = max(nums)
            right = sum(nums)

            while left < right:
                mid = (left + right) // 2
                limit = mid

                curr_sum = 0
                subarrays = 1

                for n in nums:
                    curr_sum += n
                    if curr_sum > limit:
                        subarrays += 1
                        curr_sum = n

                if subarrays <= k:
                    right = mid
                else:
                    left = mid + 1

            return left
    