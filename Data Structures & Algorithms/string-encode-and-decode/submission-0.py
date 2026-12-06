class Solution:
# 題目會給一串字串列表（string list），我們要把他變成一串 字串
    def encode(self, strs: List[str]) -> str:
        part = []

        for s in strs:
            part.append(str(len(s))) #這邊記得要把數字 轉型 成自
            part.append("#")
            part.append(s)
        encoded_string = "".join(part)

        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0
        while i < len(s):
            j = s.find("#",i)
            length = int(s[i:j])
            word = s[ j+1 : j+1+length]

            decoded_strs.append(word)
            i = j+1+length
       
        return decoded_strs;