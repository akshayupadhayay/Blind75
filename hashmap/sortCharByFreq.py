from collections import Counter


def frequencySort(s: str) -> str:
    # Step 1: Count frequencies
    count = Counter(s)

    # Step 2: Bucket Sort (frequency as index)
    buckets = [[] for _ in range(len(s) + 1)]
    for char, freq in count.items():
        buckets[freq].append(char)

    # Step 3: Build result from highest frequency down to 1
    res = []
    for freq in range(len(buckets) - 1, 0, -1):
        for char in buckets[freq]:
            res.append(char * freq)  # Repeat character by its frequency

    return "".join(res)


print(frequencySort("tree"))