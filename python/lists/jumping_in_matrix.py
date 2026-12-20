"""

PROBLEM:

we are given a n x n matrix and a starting point [i,j]. we move to the position with the smallest number in row we are currently in.
if we are already in it then we can move to the position with the smallest number in the same column.
we have to print the position we can reach from the starting point from which we cannot go anywhere else

EXAMPLE:

Sample Input 

3
1 1
9 2 3
4 5 6
3 8 1

Sample Output 

2 2

"""

def jump_in_matrix() -> None:

    import math

    n = int(input())
    x,y = [int(x) for x in input().split()]
    matrix = [[int(x) for x in input().split()] for _ in range(n)]

    #precompute the column index of the smallest number in each row
    min_row = [math.inf for _ in range(n)]
    for i in range(n):
        mn_idx = 0
        for j in range(n):
            if(matrix[i][j] < matrix[i][mn_idx]):
                mn_idx = j 
        min_row[i] = mn_idx

    #precompute the row index of the smallest number in each column
    min_column = [math.inf for i in range(n)]
    for i in range(n):
        mn_idx = 0
        for j in range(n):
            if(matrix[j][i] < matrix[mn_idx][i]):
                mn_idx = j 
        min_column[i] = mn_idx

    while(True):
        startValue = matrix[x][y]

        #look up the precomputed best indices 
        mn_row_idx = min_row[x]
        mn_col_idx = min_column[y]
        #values for current row and column
        mn_row = matrix[x][min_row[x]]
        mn_col = matrix[min_column[y]][y]

        #move to the smallest element in the current row if it's smaller
        if mn_row < startValue: 
            y = mn_row_idx
            continue

        # if already at a row's minimum, move to the column's minimum
        if mn_col < startValue:
            x = mn_col_idx
            continue

        #stop if neither row and column have a smaller number 
        break

    print(x,y)

if __name__ == "__main__":
    jump_in_matrix()