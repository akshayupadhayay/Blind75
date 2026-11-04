def secHighFreq(s1: str) -> str:
    d1 = {}
    max_val = float("-inf")
    second_max = float("-inf")

    for ch in s1:
        d1[ch] = d1.get(ch, 0) + 1

    for v in d1.values():
        if v > max_val:
            second_max = max_val
            max_val = v
        elif v > second_max and v <= max_val:
            second_max = v

    return "".join(k for k, v in d1.items() if v == second_max)


print(secHighFreq("abbccddddeffaa"))  # {a:3, b:2, c:2, d:4, e:1, f:2}
