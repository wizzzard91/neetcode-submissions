class Solution:
    def med(self, a: int, b: int, c: int) -> int:
        # () & () & ()
        # (a & b) | (b & c) | (c & a)
        # (a & b) | c & (a | b)
        if a == b:
            return a
        elif b == c:
            return b
        else:
            return c
    
    
    def getSum(self, a: int, b: int) -> int:
        #. 0...0011. 3
        #. 0110. 6
        # xor - 0101
        # &, < 1- 0100
        # xor - 0001
        # &, < 1 - 1000
        # xor - 1001
        # &, < 1 - 0000
        
        #. ^ >> 
        
        #   11111100. -41 =    -2^8+2^7+...+2^2
        #   10000101. -250  = -2^8+2^2 + 2^0
        #   00001000 = carry
        #.  10000001. -254
        #. 100000001. res
    #xor: 100000001         
        # xor - 11001
        # &, < 1 - 01000
        #    1
        
        
        
        
        # a. 00010100 
        # b. 00011110
        # cr 00000000          
        
        result = 0
        carry = 0
        mask = 1
        for i in range(32):
            xor = carry ^ (a & mask) ^ (b & mask)
            result ^= xor
            #        (c       a   b)
            # carry = ((carry & a) | b & ~((~a & ~carry))    & mask) << 1
            # c & (a | b & )
            carry = self.med(a & mask, b & mask, carry & mask) << 1
            # carry = ((a & b) | carry & (a | b) & mask) << 1
            
            
            # c a b   res  ~c ~a ~b ~((~a & ~c)) (a | c)
            # 0 0 0   0    1  1  1    0          0
            # 0 0 1   0    1  1  0    0          0         
            # 0 1 0   0    1  0  1    1          1
            # 0 1 1   1    1  0  0    1          1
            # 1 0 0   0    0  1  1    1          1
            # 1 0 1   1    0  1  0    1          1
            # 1 1 0   1    0  0  1    1          1
            # 1 1 1   1    0  0  0    1          1
            
            mask = mask << 1
            
            # 11111111
            # 00000000
            # 
        return result if result <= 0x7FFFFFFF else ~(result ^ 0xFFFFFFFF)
        0b01111111
        0b11111111
        # return result
        
