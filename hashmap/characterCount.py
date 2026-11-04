from collections import Counter

s1 = "aaAAaaAA"

d1 = {}

for ch in s1:
    d1[ch] = d1.get(ch, 0) + 1

for k,v in d1.items():
    if k == 'a':
        print(f"Count of lowercase 'a' is {v}")

# OR
print(Counter(s1))