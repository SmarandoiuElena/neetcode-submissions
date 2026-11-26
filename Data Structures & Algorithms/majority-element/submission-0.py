class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        def DEI(nums, l, r):

            if l == r:
                return nums[l]

            mid = l + (r - l) // 2

            a = DEI(nums, l, mid)
            b = DEI(nums, mid + 1, r)

            if a == b:
                return a
            
            times_a, times_b = 0, 0
            n = len(nums)
            for i in range(0, n):
                if nums[i] == a:
                    times_a += 1
                elif nums[i] == b:
                    times_b += 1

            if times_a > times_b:
                return a
            return b

        return DEI(nums, 0, len(nums) - 1)
