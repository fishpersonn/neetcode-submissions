class Solution:

    def encode(self, strs: List[str]) -> str:
        result= []
        for s in strs:
            result.append(f"{len(s)}#{s}")
        return "".join(result)
    def decode(self, s: str) -> List[str]:
        # "5#Hello10#HelloHello"
        # 用 i:標數字開始位置 , j:標示"#"位置
        # 用 s[start:end] 切出字段
        # 用 length 紀錄 字段長度
        result = []
        i = 0
        while i < len(s):
            j=i

            while s[j] != "#": # j往右找 "#" 位置
                j += 1

            # 找到 "#" 了，開始切字串
            length = int(s[i:j])
            start = j + 1 
            end = start + length
            result.append(s[start:end])

            i = end
        return result
