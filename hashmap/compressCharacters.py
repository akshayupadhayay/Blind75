# String p = "aaabccc";   //a3b1c3
# String q = "aaa";       //a3
# String r = "aa";        //aa
# String s = "b";         //b
# String t = "aaabc";     //a3b1c1

def compressChars(s1 : str) -> str:

    # Do not compress string if given length is less than 2 characters
    if len(s1) <= 2:
        return s1

    count = 1
    final_str = ""

    for i in range(len(s1)-1):
        if s1[i] == s1[i+1]:
            count += 1
        else:
            final_str += s1[i] + str(count)
            count = 1

    # To add the last character
    return final_str + s1[-1] + str(count)

print(compressChars("aa"))
print(compressChars("aaabccc"))