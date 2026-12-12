"""

PROBLEM:

Given a matrix of letters and a target string, check if the string appears
in any row or column (written forwards or backwards).

EXAMPLE:

Sample Input 1:

4 4
abc
abcr
asdf
zxcv
tyui

Sample Output 1:

YES

Sample Input 2:

4 4
abc
qcba
asdf
zxcv
tyui

Sample Output 2:

YES

"""

def find_word_in_matrix() -> None:
    n, m = map(int, input().split())
    target = input()
    rows = [input() for _ in range(n)]

    rev_target = target[::-1]
    found = False

    # Check if the target string (forwards or backwards) appears in any row
    for row in rows:
        if target in row or rev_target in row:
            found = True
            break

    # If not found in rows, build each column as a string and check them
    if not found:
        for j in range(m):
            col = "".join(rows[i][j] for i in range(n))
            if target in col or rev_target in col:
                found = True
                break

    print("YES" if found else "NO")

if __name__ == "__main__":
    find_word_in_matrix()
