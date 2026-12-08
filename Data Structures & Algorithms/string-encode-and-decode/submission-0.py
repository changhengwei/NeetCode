class Solution:

    def encode(self, strs: List[str]) -> str:
        # .join() is more efficient than concatenating by += in loop
        # Simple delimiter "," fails beacuse there could be this delimeter in strs
        return "".join(f"{len(i)}#{i}" for i in strs)

    def decode(self, s: str) -> List[str]:
        strs = []
        # Initialize pointer (strs[i])
        i = 0

        while i < len(s):
            # Check if the pointer encounters the next '#'
            j = i 
            while s[j] != '#':
                j += 1

            # Retrieve the length of the word
            length = int(s[i:j])

            # Move the pointer to next length num
            i = j + 1 + length

            # Append the next len of letters after the '#' to strs list
            strs.append(s[j + 1: i])

        return strs
