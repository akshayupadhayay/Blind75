from collections import Counter


def topKFrequent(nums: list[int], k: int) -> list[int]:
    # Step 1: Count frequencies
    count = Counter(nums)

    # Step 2: Bucket Sort (frequency as index)
    buckets = [[] for _ in range(len(nums) + 1)]
    for num, freq in count.items():
        buckets[freq].append(num)

    # Step 3: Build result from highest frequency down to 1, stopping at K elements
    res = []
    for freq in range(len(buckets) - 1, 0, -1):
        for num in buckets[freq]:
            res.append(num)
            if len(res) == k:
                return res
    return []


print(topKFrequent([1, 1, 2, 2, 2, 3], 2))
