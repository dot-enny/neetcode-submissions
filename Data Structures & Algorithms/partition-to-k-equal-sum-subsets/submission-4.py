class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        if sum(nums) % k != 0: return False
        subset_total = sum(nums) // k
        self.subset_sums = [0] * k
        nums.sort(reverse=True)
        
        def backtrack(i):
            if i == len(nums):
                return True

            seen = set()

            for j in range(k):
                if self.subset_sums[j] in seen:
                    continue

                if self.subset_sums[j] + nums[i] <= subset_total:
                    seen.add(self.subset_sums[j])
                    self.subset_sums[j] += nums[i]
                    if backtrack(i + 1): 
                        return True
                    self.subset_sums[j] -= nums[i]
            return False

        return backtrack(0)

