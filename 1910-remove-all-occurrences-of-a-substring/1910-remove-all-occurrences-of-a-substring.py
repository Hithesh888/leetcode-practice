class Solution(object):
    def removeOccurrences(self, s, part):
        while part in s:
            i = s.find(part)
            s = s[:i] + s[i+len(part):]

        return s
        