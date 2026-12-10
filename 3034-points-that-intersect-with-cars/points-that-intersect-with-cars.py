class Solution(object):
    def numberOfPoints(self, nums):
        """
        :type nums: List[List[int]]
        :rtype: int
        """
        p=set()
        for start, end in nums:
            for i in range(start, end+1):
                p.add(i)
        return len(p)

