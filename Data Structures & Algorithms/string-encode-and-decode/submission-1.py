class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ''

        for st in strs:
            for ch in st:
                if(ch == ''): encode = '$#@'
                encoded_str += f'{ord(ch)},'
                
            if(st == ''): 
                encoded_str += '$#@,'

            encoded_str = encoded_str[:-1]
            encoded_str += '|'

        encoded_str = encoded_str[:-1]
        return encoded_str

    def decode(self, s: str) -> List[str]:
        if(s == ''): return []
        separated = s.split('|')
        res = []
        
        for st in separated:
            chs = st.split(',')
            word = ''

            for ch in chs:
                ext = ''
                if(ch == '$#@'): ext = ''
                else: ext = chr(int(ch)) 
                word += ext

            res.append(word)
        
        return res
