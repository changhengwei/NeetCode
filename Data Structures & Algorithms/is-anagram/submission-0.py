class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): 
            return False

        alphabet = [0] * 26 

        for i in s:
            alphabet[ord(i) - 97] += 1

        for i in t:
            alphabet[ord(i) - 97] -= 1

        return all(val == 0 for val in alphabet)
        