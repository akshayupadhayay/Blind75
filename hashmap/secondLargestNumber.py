def secLargestNum(l1):
    second_largest = float("-inf")
    largest = float("-inf")

    for num in range(len(l1)):
        if l1[num] > largest:
            second_largest = largest
            largest = l1[num]
        elif l1[num] > second_largest and l1[num] <= largest:
            second_largest = l1[num]

    return second_largest if second_largest != float("-inf") else None


print(secLargestNum([12, 35, 1, 10, 34, 1]))
print(secLargestNum([float("-inf"), 1]))
