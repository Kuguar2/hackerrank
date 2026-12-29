"""

PROBLEM:

we are given a n x n matrix with integers. an integer at position [i,j] represents knowledge level of a student.

the student can pass the exam if his knowledge level is >= 7 or an average level of knowledge of students in the same row and column + his own is >= 7 
while not counting towards the average students with smaller knowledgle level than the student we are currently checking.

we have to determine which students will pass so our output is the matrix with values 0 and 1 where 1 means passed and 0 not passed

EXAMPLE:

Sample Input 

4
1 1 2 1
7 1 9 1
1 1 9 1
1 1 9 1

Sample Output 

0 0 1 0
1 0 1 0
0 0 1 0
0 0 1 0

"""

def test_who_will_pass_2() -> None:

    N = int(input())

    matrix = [list(map(int,input().split())) for _ in range(N)]
    new_matrix = [[0] * N for _ in range(N)]
    # Precompute the transposed matrix so columns can be accessed easily as tuples
    transpose_matrix = list(zip(*matrix))

    for i in range(N):
        for j in range(N):
            # Condition 1: Student passes automatically if their own score is >= 7
            if matrix[i][j] >= 7:
                new_matrix[i][j] = 1
                continue

            # Gather all students in row i and column j.
            # Slice column j around index i to avoid counting the current student twice.
            peers = matrix[i] + list(transpose_matrix[j][:i] + transpose_matrix[j][i+1:])
            
            total = 0
            valid_count = 0

            # Filter for peers (including self) whose score is >= the current student's score
            for val in peers:
                if matrix[i][j] <= val:
                    total += val
                    valid_count += 1
            
            if total/valid_count >= 7:
                new_matrix[i][j] = 1

    for row in new_matrix:
        print(*row)

if __name__ == "__main__":
    test_who_will_pass_2()