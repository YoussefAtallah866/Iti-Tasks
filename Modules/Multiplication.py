def multiplication_table(num):
    l=[]
    for j in range (1,num+1):
        for i in range(1,j+1):
            # print(f"{i}x{j}={j*i}")
            k=f"{i}x{j}={j*i}"
            l.append(k)
    return l