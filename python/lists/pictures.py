"""

PROBLEM:

we want to hang a picture on a wall that is a rectangle of size H x W and the picture is of size Y x X
the wall is filled with 0s and 1s where 0 means that part of wall is free and 1 means it is not.
we check hether it is possible to fit the new picture on the wall. the picture cannot be rotated

EXAMPLE:

Sample Input 

3 4 2 3
0 0 0 0
0 1 0 1
0 0 0 0

Sample Output 

False

"""

def pictures() -> None:

    H, W, Y, X = map(int, input().split())
    matrix = [list(map(int, input().split())) for _ in range(H)]

    #check if any valid top-left starting position (i,j) can hold the picture
    exists = any(
        # check if all cells inside Y x X area starting at (i,j) are free
        all(matrix[i + m][j + n] == 0 for m in range(Y) for n in range(X))
        for i in range(H - Y + 1)
        for j in range(W - X + 1)
    )

    print(exists)

if __name__ == "__main__":
    pictures()
