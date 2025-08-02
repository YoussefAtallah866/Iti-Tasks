def vowels(word):
    count = 0
    for i in range(len(word)):
        if word[i] in ["o", "u", "i", "e", "a",'O','U','I','E','A']:
            count += 1
    return count

