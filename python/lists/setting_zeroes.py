"""

PROBLEM:

we are given a n x m matrix and if at some point [i,j] number zero appears then we have to set all values in row i and column j to 0.
we have to print out the matrix as the output

EXAMPLE:

Sample Input 

3 3
1 2 3
4 0 6
7 8 9

Sample Output 

1 0 3
0 0 0
7 0 9

"""

def setting_zeroes() -> None:

    N,M = map(int,input().split())

    matrix = [list(map(int,input().split())) for _ in range(N)]
    zero_row = [False] * N
    zero_col = [False] * M

    #record which rows and columns contain at least one zero
    for i in range(N):
        for j in range(M):
            if matrix[i][j] == 0:
                zero_row[i] = True
                zero_col[j] = True

    #set marked rows and columns to zero
    for i in range(N):
        if zero_row[i]:
            matrix[i] = [0] * M
        else:
            for j in range(M):
                if zero_col[j]:
                    matrix[i][j] = 0
                    
    for row in matrix:
        print(*row)

if __name__ == "__main__":
    setting_zeroes()