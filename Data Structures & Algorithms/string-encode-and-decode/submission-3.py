class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []
        for s in strs:
            result.append(f"{len(s)}#{s}")
        return "".join(result)
    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        # 用雙指標定位 i:數字開頭位置,j=#位置
        # start , end ,length
        # word = s[ start : end]
        while i < len(s):
            j = i
            
            # 還沒碰到 "#" ,j就往右找
            while s[j] != "#":
                j += 1
            
            # 找到 "#" 了，開始切字串
            length = int(s[i:j])
            start = j + 1
            end = start + length
            result.append( s[ start : end ])
            i = end
        
        return result
                