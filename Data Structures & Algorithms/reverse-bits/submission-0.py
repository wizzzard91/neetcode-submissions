class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0b00
        for i in range(32):
            result = result << 1
            result += (0b01 & n)
            n = n >> 1
        return result