"""

PROBLEM:

we are given a string and we have to check whether it is possible to obtain a palindrome by removing up to 2 letters from the string.
(it is case insensitive)

EXAMPLE:

Sample Input 1

AcccAAAAAAAAA

Sample Output 1

NO

Sample Input 2

AcAcBBCCCCBBAA

Sample Output 2

YES

"""


def check_palindrome() -> None:
    #we start from both ends of the string and move inwards toward the middle because in a palindrome letters on opposite end of string must be the same
    def is_pal(left: int,right: int,deletions: int) -> bool:
        while left < right:
            #check whether the outer letters match, as required in a palindrome
            if(string[left] == string[right]):
                #move pointers further inside string
                left += 1
                right -= 1
            else:
                #if we already used all deletions and still have a mismatch, the string cannot be a palindrome
                if deletions == 0:
                    return False
                #recursively check if skipping either left or right mismatched letter works 
                return(
                    is_pal(left + 1,right,deletions - 1) or
                    is_pal(left,right - 1,deletions - 1)
                )
        return True

    string = input().lower()
    print("YES" if is_pal(0,len(string) - 1, 2) else "NO")

if __name__ == "__main__":
    check_palindrome()