from collections import Counter

class Solution(object):
    def numRabbits(self, answers):
        """
        :type answers: List[int]
        :rtype: int
        """
        counts = Counter(answers)
        total_rabbits = 0

        for x, count in counts.items():
            group_size = x + 1
            groups = (count + x) // group_size
            total_rabbits += groups * group_size

        return total_rabbits