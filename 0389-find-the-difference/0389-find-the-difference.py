class Solution(object):
    def findTheDifference(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        i=0
        j=0
        n=len(s)
        m=len(t)
        sorted_s=sorted(s)
        sorted_t=sorted(t)
        while i<n and j<m:
            if sorted_s[i]!=sorted_t[j]:
                return sorted_t[j]
            i+=1
            j+=1
        return sorted_t[-1] #O(nlogn) time complexity
         