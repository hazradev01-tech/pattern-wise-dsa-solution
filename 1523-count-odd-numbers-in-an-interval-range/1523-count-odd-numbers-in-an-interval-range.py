class Solution(object):
    def countOdds(self, low, high):
        """
        :type low: int
        :type high: int
        :rtype: int
        """
        return (high + 1) // 2 - low // 2 
        #low = 3, high = 7: (7 + 1) // 2 - 3 // 2 = 4 - 1 = 3 ([3, 5, 7])
        #low = 8, high = 10: (10 + 1) // 2 - 8 // 2 = 5 - 4 = 1 ([9])
        #low = 0, high = 0: (0 + 1) // 2 - 0 // 2 = 0 - 0 = 0