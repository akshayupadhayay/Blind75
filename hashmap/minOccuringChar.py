def minChar(s1: str) -> str:

    d1 = {}
    maxCount = float("inf")
    maxKey = ""

    for ch in s1:
        d1[ch] = d1.get(ch, 0) + 1

    for k, v in d1.items():
        if v < maxCount:
            maxCount = v
            maxKey = k

    return maxKey


print(minChar("faabbbcc"))
