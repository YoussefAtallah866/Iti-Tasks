def count(word):
    indexes=[]
    for i in range(len(word)):
        if word[i]=="i":
            indexes.append(i)
    return indexes