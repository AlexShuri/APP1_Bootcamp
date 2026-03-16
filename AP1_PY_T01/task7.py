def inputSize():
    inputList=list(map(int,input("Введите размер матрицы(rows, cols):").split()))
    return inputList

def inputMatrix(rows,cols):
    matrix=[]
    for i in range(rows):
        row=[]
        while True:
            row=list(map(int, input().split()))
            if len(row)!=cols:
                print("Количество элементов несоответствует заданому кол-во")
                continue
            elif len(row)==cols:
                matrix.append(row)
                break
    return matrix

def maxS(matrix, rows, cols):
    result=matrix[0][0]
    coord=(0, 0)
    for y in range(rows):
        for x in range(cols):
            if (y, x) == coord:
                if y+1<rows and x+1<cols:
                    if matrix[y][x+1] > matrix[y+1][x]:
                        result+=matrix[y][x+1]
                        new_coord=(coord[0], coord[1]+1)
                        coord = new_coord
                    elif matrix[y][x+1] < matrix[y+1][x]:
                        result+=matrix[y+1][x]
                        new_coord = (coord[0]+1, coord[1])
                        coord = new_coord
                elif y==rows-1 and x+1<cols:
                    result+=matrix[y][x+1]
                    new_coord = (coord[0], coord[1] + 1)
                    coord = new_coord
                elif y+1>rows and x==cols-1:
                    result+=matrix[y+1][x]
                    new_coord = (coord[0]+1, coord[1])
                    coord=new_coord
                elif y==rows and x==cols:
                    result+=matrix[y][x]
            else:
                continue
    return result

def main():
    inputListSize=inputSize()
    rows=inputListSize[0]
    cols=inputListSize[1]
    matrix=[]
    matrix=inputMatrix(rows,cols)
    result=maxS(matrix, rows, cols)
    print(result)

main()