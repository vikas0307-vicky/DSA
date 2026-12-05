# class Solution(object):
#     def coinChange(self, coins, amount):
#         """
#         :type coins: List[int]
#         :type amount: int
#         :rtype: int
#         """
#         dp = [float('inf')] * (amount + 1)
#         dp[0] = 0
        
#         for i in range(1, amount + 1):
#             for coin in coins:
#                 if i - coin >= 0:
#                     dp[i] = min(dp[i], 1 + dp[i - coin])
        
#         return dp[amount] if dp[amount] != float('inf') else -1

class Solution(object):
    def coinChange(self, coins, amount):
        if amount==0:
            return 0
        coins=[c for c in coins if c<=amount]
        if not coins:
            return -1
        bm=1<<amount
        visited=bm
        steps=0
        while bm:
            if bm&1:
                return steps
            nm=0
            for coin in coins:
                nm|=(bm>>coin)
            bm=nm&~visited
            visited|=bm
            steps+=1
        return -1
        