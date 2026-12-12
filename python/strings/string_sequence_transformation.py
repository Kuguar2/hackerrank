"""

PROBLEM:

we are given a string of length n and m operations to do on it. one edit operation consists of 2 integers a,b and string s
We have to print the string we get from performing all the operations and also the longest string that was obtained in the process
(if multiple of same length then print the one that appeared first)

EXAMPLE:

Sample Input 1

10 5
AAAAAAAAAA
0;1;BBB
4;8;C
2;3;DDD
0;1;E
4;5;F

Sample Output 1

EDDDFA
BBBAAAAAAAA

Sample Input 2

5 1
ABCDE
3;2;X

Sample Output 2

ABXE
ABCDE

"""

def transform_string() -> None:
    n, m = map(int, input().split())
    baseS = input()
    # starting from our base string since it could be the longest one 
    longest_s = baseS

    for i in range(m):
        x,y, rep = input().split(';')
        x,y = int(x), int(y)

        # in case our input is the opposite diretion e.g. 6:4
        if(x < y):
            baseS = baseS[:x] + rep + baseS[y+1:]
        else:
            baseS = baseS[:y] + rep + baseS[x+1:]

        if len(baseS) > len(longest_s):
            longest_s = baseS
        
    print(baseS)
    print(longest_s)

if __name__ == "__main__":
    transform_string()