# Pushed: 2026-11-24 04:16:12 UTC
# Difficulty: Medium
# Runtime: 12 ms
# Memory: 15.7 MB

class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort()

        out = [intervals[0]]

        for i in range(1,len(intervals)):
            if intervals[i][0] <= out[-1][1]:
                out[-1][1] = max(out[-1][1], intervals[i][1])
            else:
                out.append(intervals[i])
        
        return out
        