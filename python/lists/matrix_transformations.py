"""

PROBLEM:

there are 3 operations on a matrix 
RR x - reverse row x
RC x - reverse a column x
T - change columns into rows

we are given an m x n matrix we have to print the matrix after performing all the operations in order they appear

EXAMPLE:

Sample Input 

2 2
1 2
3 4
3
RR 0
RC 0
T

Sample Output 

3 2
1 4

"""

def transform_matrix() -> None:

    M,N = map(int, input().split())

    matrix = [list(map(int,input().split())) for _ in range(M)]

    K = int(input())

    for _ in range(K):
        operations = input().split()
        operation = operations[0]
        
        if operation == "RR":
            #reverse row x by swapping elements from both ends moving toward the middle
            x = int(operations[1])
            for i in range(N // 2):
                matrix[x][i], matrix[x][N - 1 - i] = matrix[x][N - 1 - i], matrix[x][i] 
                
        elif operation == "RC":
            #reverse column x by swapping elements from top and bottom moving toward the middle
            x = int(operations[1])
            for i in range(M // 2):
                matrix[i][x], matrix[M - 1 - i][x] = matrix[M - 1 - i][x], matrix[i][x]
        elif operation == "T":
            #create a new grid with swapped dimensions
            new_matrix = [[0] * M for _ in range(N)]
            # copy each element to its flipped position so rows become columns
            for i in range(M):
                for j in range(N):
                    new_matrix[j][i] = matrix[i][j]
            matrix = new_matrix
            M,N = N,M
            
    for row in matrix:
        print(*row)

if __name__ == "__main__":
    transform_matrix()