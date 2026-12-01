class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): 
            return False

        # Use ( [] * int ) to create a long repeated list quickly
        # Use index (0-25) as the alphabet list, so don't need a dict
        alphabet = [0] * 26 

        # Only for lowercase letters, without unicode
        for i in s:
            alphabet[ord(i) - 97] += 1

        for i in t:
            alphabet[ord(i) - 97] -= 1

        # all(iterable)
        return all(val == 0 for val in alphabet)
        