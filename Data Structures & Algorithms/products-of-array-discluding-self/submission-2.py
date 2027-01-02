class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len (nums)
        
        prefix = [1] * n # prefix[i] 存左邊所有數乘機，包含自己
        postfix = [1] * n # postfix[i] 存右邊所有數乘機，包含自己
        result = [1] * n 

        # 1. 初始化邊界（因為包含自己，起點就是自己的值）
        prefix[0] = nums[0]
        for i in range(1,n):
            prefix[i] = prefix [i-1] * nums [i]
        
        # 2. 初始化邊界，從倒數第二格 (n - 2) 往左推到 0
        postfix[n - 1] = nums[n - 1]
        for i in range(n-2,-1,-1):
            postfix[i] = postfix [i+1] * nums [i]
        
        # 3. 算左右乘積 相乘
        for i in range(n):
            left = prefix[i-1] if i > 0 else 1
            right = postfix[i+1] if i < n-1 else 1
            result[i] = left * right
        return result