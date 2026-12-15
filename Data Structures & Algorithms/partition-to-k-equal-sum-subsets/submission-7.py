class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        if sum(nums) % k != 0: return False
        subset_sum = sum(nums) // k
        subsets = [0] * k
        nums.sort(reverse=True)

        def backtrack(i):
            if i == len(nums):
                return True
            
            seen = set()

            for j in range(k):
                if subsets[j] in seen:
                    continue

                if subsets[j] + nums[i] <= subset_sum:
                    seen.add(subsets[j])
                    subsets[j] += nums[i]
                    if backtrack(i + 1):
                        return True
                    subsets[j] -= nums[i]

            return False
        
        return backtrack(0)

