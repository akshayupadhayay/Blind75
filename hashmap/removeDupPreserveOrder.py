def removeDuplicate(s):
    #Banana -> Ban

    l1 = []
    seen = set()

    for ch in s:
        if ch not in seen:
            l1.append(ch)
            seen.add(ch)
    
    return "".join(l1)

print(removeDuplicate("Banana"))