class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        # 全部初始化為 1（乘法單位元素）：
        # prefix[0] 左邊沒數字、postfix[n-1] 右邊沒數字，維持 1 即可，省去邊界特判
        prefix = [1] * n   # prefix[i]：存 index i 「左邊」所有元素的乘積（不包含自己）
        postfix = [1] * n  # postfix[i]：存 index i 「右邊」所有元素的乘積（不包含自己）
        result = [1] * n

        # 1. 由左往右計算前綴積 (Prefix)
        # 從 index 1 開始（因為要參考 i-1，且 index 0 已經是 1）
        for i in range(1, n):
            prefix[i] = prefix[i - 1] * nums[i - 1]

        # 2. 由右往左計算後綴積 (Postfix)
        # 從倒數第二格 (n-2) 往左推到 index 0（終點寫 -1 才會包含 0）
        for i in range(n - 2, -1, -1):
            postfix[i] = postfix[i + 1] * nums[i + 1]

        # 3. 每個位置的答案 = 左側乘積 * 右側乘積（同 index 直接對齊相乘）
        for i in range(n):
            result[i] = prefix[i] * postfix[i]

        return result