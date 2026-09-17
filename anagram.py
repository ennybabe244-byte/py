def is_anagram(str1, str2):
    if len(str1) != len(str2):
        return False
    counter1 = {}

    str1 = str1.lower()
    for everyitem1 in str1:
        if everyitem1 not in counter1:
            counter1[everyitem1] = 1
        else:
            counter1[everyitem1] += 1


    str2 = str2.lower()
    for everyitem2 in str2:
        if everyitem2 not in counter1:
            return False
        else:
            counter1[everyitem2] -= 1


    for everykey in counter1:
        if counter1[everykey] == 0:
            continue
        else:
            return False
    return True