#ci - круг
#sq - квадрат
def readFile():
    with open('input_3.txt', 'r') as file:
        matrix=[list(map(int, line.split())) for line in file]
        return matrix

def visitMatrix(row,col):
    return [[False for _ in range(col)] for _ in range(row)]

def is_sq(figure, row, col):
    rows=max(x for x,y in figure)-min(x for x,y in figure)+1
    cols=max(y for x,y in figure)-min(y for x,y in figure)+1
    if rows*cols==len(figure):
        return True
    elif rows*cols!=len(figure):
        return False

def fig(matrix):
    ci, sq=0, 0
    row=len(matrix)
    col=len(matrix[0])
    visit=visitMatrix(row, col)
    list_sosed=[(-1, 0), (1, 0), (0, -1), (0, 1)]
    for i in range(row):
        for j in range(col):
            if matrix[i][j]==1 and visit[i][j]==False:
                figure=[]
                que=[(i,j)]
                visit[i][j]=True
                while que:
                    x, y = que.pop(0)
                    figure.append((x, y))
                    for dx, dy in list_sosed:
                        zx, zy = x+dx, y+dy
                        if 0<=zx<row and 0<=zy<col:
                            if matrix[zx][zy]==1 and visit[zx][zy]==False:
                                visit[zx][zy]=True
                                que.append((zx,zy))
                if is_sq(figure, row, col):
                    sq+=1
                else:
                    ci+=1
    return ci, sq



def main():
    matrix=readFile()
    ci,sq=fig(matrix)
    print(sq, ci)

main()