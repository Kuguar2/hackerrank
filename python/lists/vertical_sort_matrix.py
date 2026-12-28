"""

PROBLEM:

we are given a n x m matrix and we are supposed to print this matrix with sorted(non-decreasing) columns

EXAMPLE:

Sample Input 0

5 4
4 2 5 1 2
4 5 6 2 3
0 2 3 8 1
9 9 9 1 2

Sample Output 0

0 2 3 1 1 
4 2 5 1 2 
4 5 6 2 2 
9 9 9 8 3 

"""

def vertical_sort() -> None:

    n,m = list(map(int,input().split()))

    matrix = [list(map(int,input().split())) for _ in range(m)]

    # transpose rows and columns via zip(*matrix) so each column can be sorted
    sorted_cols = [sorted(col) for col in zip(*matrix)]

    #transpose sorted columns back into rows and print
    for row in zip(*sorted_cols):
        print(*row)


if __name__ == "__main__":
    vertical_sort()