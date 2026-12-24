def match_words(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            lst.append(word)
    
    print("List of words with first and last charcter same\n", lst)
    return ctr

count = match_words(['abc', 'cgc', 'zxy', 'aha', '4563'])
print("Nuber of wors having first and last charcter same:", count)