# 3. Longest Substring Without Repeating Characters
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_index = {}
        start = 0
        max_len = 0
        for i, ch in enumerate(s):
            if ch in last_index and last_index[ch] >= start:
                start = last_index[ch] + 1
            last_index[ch] = i
            curr_len = i - start + 1
            if curr_len > max_len:
                max_len = curr_len
        return max_len

if __name__ == "__main__":
    sol = Solution()
    examples = ["abcabcbb", "bbbbb", "pwwkew", "", "au"]
    for s in examples:
        print(f"{s!r} -> {sol.lengthOfLongestSubstring(s)}")
