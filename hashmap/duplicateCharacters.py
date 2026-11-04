def dupChars(s1: str) -> str:
    d1 = {}
    dup = []

    for ch in s1:
        d1[ch] = d1.get(ch, 0) + 1

    for k, v in d1.items():
        if v > 1:
            dup.append(k)

    return "".join(dup)


print(dupChars("abcdefbcaffg"))
