# Problem: Find the length of the longest substring without repeated characters.
# Sliding window + set.
# Time: O(n) | Space: O(min(n, character set size))

def longest_substring(s):
    seen = set()
    left = 0
    best = 0

    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1

        seen.add(s[right])
        best = max(best, right - left + 1)

    return best


print(longest_substring("abcabcbb"))  # 3
print(longest_substring("bbbb"))      # 1
print(longest_substring("pwwkew"))    # 3
print(longest_substring(""))          # 0
