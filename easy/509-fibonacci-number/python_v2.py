# Pushed: 2026-11-27 18:57:16 UTC
# Difficulty: Easy
# Runtime: 18 ms
# Memory: 12.1 MB

class Solution(object):
    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n == 0:
            return 0

        prev = 0
        curr = 1
        num = 1
        for i in range(2, n+1):
            num = prev + curr
            prev = curr
            curr = num
        
        return num
        