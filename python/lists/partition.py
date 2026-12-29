"""

PROBLEM:

we are given a list n of integers. we want to find two sublists for which sum of every 2-nd element is equal to sum of every third elementś
if there is more than one find the biggest sum
the sublists can overlap and the same element can be used in both sums

EXAMPLE:

Sample Input 

7
-1 1 3 2 4 5 0

Sample Output 

8

Explanation 

The result 8 we can get for the following sublists:

A = (1,3,2,4,5) -> taking every second element: 1+2+5=8

B = (3,2,4,5) -> taking every third element: 3+5=8

"""

def partition() -> None:

    n = int(input())
    main_list = list(map(int,input().split()))

    sums_a: set[int] = set()
    sums_b: set[int] = set()

    for i in range(n):
        current_sublist = []
        for j in range(i,n):
            current_sublist.append(main_list[j])
            
            sums_a.add(sum(current_sublist[::2]))
            
            sums_b.add(sum(current_sublist[::3]))

    common_sums = sums_a & sums_b
    print(max(common_sums))

if __name__ == "__main__":
    partition()