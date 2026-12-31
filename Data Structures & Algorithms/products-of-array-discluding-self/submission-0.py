class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
         # 乘積的英文是 product
        # 題目時間複雜度 有 O(n) 
        # 空間複雜度 有 O(n) 和 O(1)解  下面為O(1)
        n = len(nums)
        ans = [1]*n

        # 由左到右，把ans 當成 prefix 暫存區 寫進去
        # ans[i] 代表 nums[i]這個位置左邊所有數的乘積
            # for loop 記憶口訣range(起點,終點,步伐大小)； i 包含起點，不包含終點
        for i in range(1,n):
            ans[i] = nums[i-1] * ans[i-1]
        

        # 由右到左，把 R 當成當前位置右邊所有數的乘積
        R = 1 # 因為最右邊的數，右邊沒有東西
        for i in range( n-1, -1 , -1):
            
            # 這列代表 答案output = 這個位置的左邊乘積 * 這個位置的右邊乘積
            ans[i] = ans[i] * R 

            # 在進入下圈 loop時候，要先更新 R 給下個左邊位置的人使用
            R = R * nums[i]

        return ans 