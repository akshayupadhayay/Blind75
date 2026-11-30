def maxMin(l1):
    # [2,1,3,6,2,7,8,0]

    max = float("-inf")
    min = float("inf")

    for num in range(len(l1)):
        if l1[num] > max:
            max = l1[num]
        elif l1[num] < min:
            min = l1[num]

    return max, min


print(maxMin([2, 1, 3, 6, 2, 7, 8, 0]))
