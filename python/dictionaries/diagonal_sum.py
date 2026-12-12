"""

PROBLEM:

given a N x M matrix we need to find the diagonal whose sum is the largest in the matrix 
(we need to remember about diagonals from left to right and vice versa) 

EXAMPLE:

Sample Input 

3 3
1 2 3
4 5 6
7 8 9

Sample Output 

15

"""

def calculate_diagonal_sum() -> None:
    n,m = map(int, input().split())
    if n == 0 or m == 0:
        print(0)
        return


    matrix = [list(map(int,input().split())) for _ in range(n)]

    diagonal_left: dict[int,int] = {}
    diagonal_right: dict[int,int] = {}

    for i in range(n):
        for j in range(m):
            value = matrix[i][j]
            # we use the fact that diagonals from left to right nodes have the same value for subtraction of their coordinates
            key_right = i - j
            diagonal_right[key_right] = diagonal_right.get(key_right,0) + value

            # we use the fact that diagonals from right to left nodes have the same value for addition of their coordinates
            key_left = i + j 
            diagonal_left[key_left] = diagonal_left.get(key_left,0) + value
        
    print(max(max(diagonal_left.values()),max(diagonal_right.values())))

if __name__ == "__main__":
    calculate_diagonal_sum()