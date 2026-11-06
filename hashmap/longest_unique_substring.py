def longestUniqueSubstring(s):
    charSet = set()
    l = 0
    size = 0
    longest_substring = ""

    for r in range(len(s)):
        while s[r] in charSet:
            charSet.remove(s[l])
            l += 1

        charSet.add(s[r])

        if r - l + 1 > size:
            size = r - l + 1
            longest_substring = s[l:r+1]

    print("Longest substring:", longest_substring)
    return size


print("Length:", longestUniqueSubstring("abcabcbb"))