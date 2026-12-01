class Solution(object):
    def integerBreak(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n <= 3:
            return n - 1

        quotient, remainder = divmod(n, 3)

        if remainder == 0:
            return 3 ** quotient
        if remainder == 1:
            return (3 ** (quotient - 1)) * 4
        return (3 ** quotient) * 2