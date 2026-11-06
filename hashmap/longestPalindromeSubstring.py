def longestPalindromeSubstring(s1: str) -> str:

    res = ""
    resLen = 0

    for i in range(len(s1)):
        l, r = i, i
        # odd substrings
        while l >= 0 and r < len(s1) and s1[l] == s1[r]:
            if (r - l + 1) > resLen:
                res = s1[l : r + 1]
                resLen = r - l + 1
            l -= 1
            r += 1

        l, r = i, i + 1
        # even substrings
        while l >= 0 and r < len(s1) and s1[l] == s1[r]:
            if (r - l + 1) > resLen:
                res = s1[l : r + 1]
                resLen = r - l + 1
            l -= 1
            r += 1

    return res


print(longestPalindromeSubstring("babad"))
print(longestPalindromeSubstring("cbbd"))
