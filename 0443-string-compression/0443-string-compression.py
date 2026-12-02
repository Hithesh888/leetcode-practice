class Solution(object):
    def compress(self, chars):
        n = len(chars)
        indx = 0
        i = 0

        while i < n:
            ch = chars[i]
            count = 0

            while i < n and chars[i] == ch:
                count += 1
                i += 1

            chars[indx] = ch
            indx += 1

            if count > 1:
                for num in str(count):
                    chars[indx] = num
                    indx += 1

        return indx