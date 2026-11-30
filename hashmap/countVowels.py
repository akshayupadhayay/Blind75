def countVowels(s):

    vowels = "aeiouAEIOU"
    v_count = 0
    c_count = 0

    for ch in s:
        if ch in vowels:
            v_count += 1
        elif ch.isalpha():
            c_count += 1
        
    return (f"Vowels: {v_count} and Consonent: {c_count}")

print(countVowels("Python3"))