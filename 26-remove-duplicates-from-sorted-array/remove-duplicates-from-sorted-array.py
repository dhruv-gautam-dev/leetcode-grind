class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        hashmap = {}
        k=0
        for num in nums:
            if num not in hashmap:
                hashmap[num] = True
                nums[k]= num
                k = k+1
            
        return k 
        