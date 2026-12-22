class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sd,st = {},{}
        for i in s:
            sd[i] = 1 + sd.get(i,0)
        for i in t:
            st[i] = 1 + st.get(i,0)
        return sd == st