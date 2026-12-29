"""

PROBLEM:

We have to check whether sudoku is correctly solved. we only have to check rows and columns (3x3 squares not needed)
Each row and each column must contains every number from 1 to 9

Additionally we will check if diagonals also contain every digit from 1 to 9

False if sudoku is incorrect
X if sudoku is correct and additionally each diagonal also has every number from 1 to 9
True if sudoku is correct and it is not X variant

EXAMPLE:

Sample Input 

1 7 8 4 9 6 2 3 5
3 5 2 1 7 8 6 4 9
6 4 9 2 5 3 1 8 7
9 3 4 6 1 7 5 2 8
8 2 7 3 4 5 9 1 6
1 6 5 9 8 2 3 7 4
5 7 3 8 6 1 4 9 2
2 9 6 7 3 4 8 5 1
4 8 1 5 2 9 7 6 3

Sample Output 

False

"""

def simple_sudoku() -> None:

    grid = [list(map(int,input().split())) for _ in range(9)]
    target = set(range(1,10))

    rows_valid = all(set(row) == target for row in grid)
    cols_valid = all(set(col) == target for col in zip(*grid))

    if not (rows_valid and cols_valid):
        print("False")
    else:
        diag1 = {grid[i][i] for i in range(9)}
        diag2 = {grid[i][8-i] for i in range(9)}
        
        if diag1 == target and diag2 == target:
            print("X")
        else:
            print("True")

if __name__ == "__main__":
    simple_sudoku()