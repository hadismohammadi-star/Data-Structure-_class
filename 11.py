def func(n):

    # بخش اول → 3n^2
    for i in range(n):
        for j in range(n):
            print(i)        # 1
            print(j)        # 2
            print(i + j)    # 3


    # بخش دوم → 4(n-2)
    for i in range(n-2):
        a = b   # 1
        b = c   # 2
        c = d   # 3
        d = e   # 4