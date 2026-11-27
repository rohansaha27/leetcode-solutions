# Pushed: 2026-11-27 13:58:19 UTC
# Difficulty: Easy
# Runtime: 15 ms
# Memory: 12.2 MB

class Solution(object):
    def fib(self, n):
        if n == 0:
            return 0

        prev = 0   # F(0)
        curr = 1   # F(1)

        for i in range(2, n + 1):
            next_num = prev + curr   # add the last two
            prev = curr              # shift forward
            curr = next_num

        return curr