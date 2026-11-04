def anagrams(s1: str, s2: str) -> bool:
    d1 = {}

    if len(s1) != len(s2):
        return False

    for ch in s1:
        d1[ch] = d1.get(ch, 0) + 1

    for ch in s2:
        if ch not in s1:
            return False

        d1[ch] -= 1

        if d1[ch] < 0:
            return False

    return True


s1 = "anagram"
s2 = "gramana"
print(anagrams(s1, s2))
