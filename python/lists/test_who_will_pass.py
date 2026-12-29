"""

PROBLEM:

we are given a n x n matrix with integers. an integer at position [i,j] represents knowledge level of a student.
the student can pass the exam if his knowledge level is >= 3 or an average level of knowledge of students around him is >= 3.
we have to determine which students will pass so our output is the matrix with values 0 and 1 where 1 means passed and 0 not passed

EXAMPLE:

Sample Input 

3
2 4 1
4 2 1
1 1 30

Sample Output 

1 1 0
1 1 1
0 1 1

"""

def test_who_will_pass() -> None:

    N = int(input())

    matrix = [list(map(int,input().split())) for _ in range(N)]
    new_matrix = [[0] * N for _ in range(N)]

    for i in range(N):
        for j in range(N):
            # student passes if his score is >= 3
            if matrix[i][j] >= 3:
                new_matrix[i][j] = 1
                continue

            # sum scores of all valid surrounding neighbors
            total = 0
            neighbors = 0

            # take max and min to avoid going out of bounds when taking the neighbors of the current student checked
            for k in range(max(0, i - 1),min(N, i + 2)):
                for m in range(max(0, j - 1), min(N, j + 2)):
                    if k == i and m == j:
                        continue
                    total += matrix[k][m]
                    neighbors += 1
                    # pass if neighbor average is >= 3
            if total/neighbors >= 3:
                new_matrix[i][j] = 1

    for row in new_matrix:
        print(*row)

if __name__ == "__main__":
    test_who_will_pass()