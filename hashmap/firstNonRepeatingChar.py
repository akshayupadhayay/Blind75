def firstNonRepChar(s1: str) -> str:
    d1 = {}

    for ch in s1:
        d1[ch] = d1.get(ch, 0) + 1

    for ch in s1:
        if d1[ch] == 1:
            return ch

    return ""


print(firstNonRepChar("abcdefbac"))
