def sorted_list(n):
    l=[]
    for i in range(n):
        values=input("entre list values: ")
        l.append(int(values))
    return l
def ascending(l):
    return sorted(l)
def descending(l):
    return sorted(l,reverse=True)    