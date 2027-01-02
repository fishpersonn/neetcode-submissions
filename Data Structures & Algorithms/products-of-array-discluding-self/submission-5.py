class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # 這版優化空間複雜度至 O(1)，時間複雜度是O(N)
        n = len(nums)
        result = [1]*n

        for i in range(1,n):
            result[i] = result[i-1] * nums[i-1] 
        
        suffix = 1 #令 suffix 為 nums[i]右邊所有數乘積
        for i in range(n-1,-1,-1):
            result[i] =  result[i] * suffix
            suffix = suffix * nums[i] 
        
        return result