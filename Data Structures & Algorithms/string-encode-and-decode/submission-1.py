class Solution:

    def encode(self, strs: List[str]) -> str:
        # encoded_string = "5#Hello5#World"
        encoded_string = "".join( f"{len(s)}#{s}"  for s in strs )
        return encoded_string

    def decode(self, s: str) -> List[str]:
        i=0
        decoded_strs = []
        while( i < len(s)):
            j = s.find("#",i)
            length = int(s[i:j])
            word = s[ j+1 : j+1+length]
            decoded_strs.append(word)

            i = j+1+length
        return decoded_strs

