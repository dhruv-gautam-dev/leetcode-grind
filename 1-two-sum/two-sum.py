class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashmap = {}
        n= len(nums)
        for i in range(n):
            comp= target - nums[i]
            if(comp in hashmap):
                return [i,hashmap[comp]]
            else:
                hashmap[nums[i]] = i 
            
        return []
        