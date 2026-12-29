"""

PROBLEM:

Eight lines with 8 characters each. k denotes white king, w denotes black rook and o denotes empty field.
There will be excactly one king and 0-63 rooks.
Print the result of the game.

mat if the king is under attack and cannot move to a safe field.

pat if the king is NOT under attack, but cannot move to a safe field

game goes on if king can move to a safe field

EXAMPLE:

Sample Input 

oooooooo
oooooooo
oooookoo
ooooowoo
oooooooo
oooowowo
oooooooo
oooooooo

Sample Output 

game goes on

"""

def mat_pat() -> None:
    king = None
    rooks = []

    #save piece coordinates
    for r in range(8):
        row = input()
        for c,cell in enumerate(row):
            if cell == 'k':
                king = (r,c)
            elif cell == 'w':
                rooks.append((r,c))

    kr,kc = king

    under_attack = False
    for rr,rc in rooks:
        # check whether king is in the same row or column as rook
        if rr == kr or rc == kc:
            under_attack = True
            break

    can_move = False
    for dr in [-1,0,1]:
        for dc in [-1,0,1]:
            #skip (0,0) since king must move
            if dr == 0 and dc == 0:
                continue
            #neigbhoring squares coordinates
            nr,nc = dr + kr, dc + kc
            #only check squares that stay inside the 8x8 board boundaries
            if 0 <= nr < 8 and 0 <= nc < 8:
                safe = True
                for rr,rc in rooks:
                    # ignore a rook neighboring the king since it can be captured
                    # if any other rook shares the row or column the square is not safe
                    if (rr,rc) != (nr,nc) and (rr == nr or rc == nc):
                        safe = False
                        break
                if safe:
                    can_move = True

    if can_move:
        print('game goes on')
    elif under_attack:
        print('mat')
    else:
        print('pat')


if __name__ == "__main__":
    mat_pat()    