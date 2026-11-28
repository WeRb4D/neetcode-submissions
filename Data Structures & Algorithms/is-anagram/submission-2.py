class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        strin1 = ''.join(sorted(s))
        strin2 = ''.join(sorted(t))

        if strin1 == strin2:
            return True
        else:
            return False
