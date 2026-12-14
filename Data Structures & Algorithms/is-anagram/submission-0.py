class Solution:
    def isAnagram(self, s, t):
        sout = {}
        tout = {}
        for i in range(0,len(s)):
            if s[i] in sout:
                sout[s[i]] += 1
            else:
                sout[s[i]] = 1
        for i in range(0,len(t)):
            if t[i] in tout:
                tout[t[i]] += 1
            else:
                tout[t[i]] = 1
        if sout == tout:
            return True
        else:
            return False