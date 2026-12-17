class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for word in strs:
            lenght_word = len(word)
            encoded_string += f"{lenght_word}#{word}"
        return encoded_string


    def decode(self, s: str) -> List[str]:

        decoded_string = []

        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            len_word = int(s[i:j])
            i = j + 1 + len_word
            word = s[j+1:i]
            decoded_string.append(word)
        return decoded_string