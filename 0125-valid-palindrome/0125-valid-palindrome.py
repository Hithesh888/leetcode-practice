class Solution(object):
    def isPalindrome(self, s):
        s = s.lower()
        n = len(s)
        r = 0
        l = n - 1

        while r < l:
            if not s[r].isalnum():
                r += 1
            elif not s[l].isalnum():
                l -= 1
            elif s[r] == s[l]:
                r += 1
                l -= 1
            else:
                return False

        return True