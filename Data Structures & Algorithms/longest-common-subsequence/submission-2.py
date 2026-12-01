class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # text1 + 1 * text2 + 1 matrix
        # dp = [[0] * (len(text2) + 1)] * (len(text1) + 1)

        # [00000000] &xxxxx

        # [&xxxxx, &xxxxx, &xxxxx, &xxxxx, &xxxxx]

        dp = [[0] * (len(text2) + 1) for _ in range(len(text1) + 1)]
        

        for i in range(len(text1) - 1, -1, -1):
            for j in range(len(text2) - 1, -1, -1):
                if text1[i] == text2[j]:
                    dp[i][j] = dp[i+1][j+1] + 1
                else:
                    dp[i][j] = max(dp[i+1][j], dp[i][j+1])
        return dp[0][0]

'''
 abcba 
a54321 
b44321
c44321
b44221
c33321
b22221
a11111 
      '''