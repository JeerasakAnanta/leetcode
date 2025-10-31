# Longest Common Prefix
# Time Complexity: O(N * M)  -> N = number of strings, M = length of shortest string


def longestCommonPrefix(strs: list[str]) -> str:
    if not strs:
        return ""
    
    prefix = strs[0]
    for s in strs[1:]:
        # shrink prefix until s starts with it
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


# Example usage
words = ["flower", "flow", "flight"]
print(longestCommonPrefix(words))  # Output: "fl"
