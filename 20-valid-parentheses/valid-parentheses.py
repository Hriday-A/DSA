class Solution:
    def isValid(self, s: str) -> bool:
        pairs={')':'(',']':'[','}':'{'}
        st=[]
        if len(s)%2:
            return False
        for i in s:
            if i in pairs:
                if not st or st.pop()!=pairs[i]:
                    return False
            else:
                st.append(i)
        return not st 
        