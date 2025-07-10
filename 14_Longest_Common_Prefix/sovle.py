from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        """
        Returns the longest common prefix among a list of strings.
        """
        if not strs:
            return ""

        # Sort strings by length (shortest first)
        strs.sort(key=len)
        first, last = strs[0], strs[-1]

        # Compare characters of the shortest and longest strings
        for i in range(len(first)):
            if first[i] != last[i]:
                return first[:i]

        return first


solution = Solution()

print(solution.longestCommonPrefix(["flower", "flow", "flight"]))
