class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        merged = []
        i, j = 0, 0
        n, m = len(word1), len(word2)

        # Alternate characters while both pointers are within bounds
        while i < n and j < m:
            merged.append(word1[i])
            merged.append(word2[j])
            i += 1
            j += 1
  
        # Append any leftover characters from word1 or word2
        if i < n:
            merged.append(word1[i:])
        if j < m:
            merged.append(word2[j:])

        return "".join(merged)