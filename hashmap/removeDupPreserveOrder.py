def remDupPresOrder(s1: str) -> str:

    seen = set()
    final_str = []

    for ch in s1:
        if ch not in seen:
            seen.add(ch)
            final_str += ch

    return "".join(final_str)


print(remDupPresOrder("programming"))
