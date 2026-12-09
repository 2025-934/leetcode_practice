class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        visited=set()
        while n!=1 and n not in visited:
            visited.add(n)
            total=0
            while n>0:
                rem=n%10
                total+=rem*rem
                n//=10
            n=total
        return n==1