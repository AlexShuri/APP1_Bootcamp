try:
    x=int(input())
    if x > 0:
        tr=[[1]]
        for i in range(1, x):
            row=[1]
            if i>0:
                for j in range(1, i):
                    row.append(tr[i-1][j-1]+tr[i-1][j])
                row.append(1)
            tr.append(row)
        for row in tr:
            print(" ".join(map(str, row)))
    else:
        print("Natural number was expected")
except ValueError:
    print("Natural number was expected")
