"""

PROBLEM:

we are given results of n matches in form: player_id:points player_id:points
if a match ended in a draw it counts as no one winning
we have to sort the players in descending order according to amount of matches they won.
if a draw then according to the number of points they got in all matches descending.
in case of another draw then in ascending order according to their identifier( as in ASCII i.e. 'Z' is before 'a')

EXAMPLE:

Sample Input 1

3
Jan:10 Artur:10
Artur:10 Karol:5
Jan:15 Karol:5

Sample Output 1

Jan
Artur
Karol

Sample Input 2

1
Jan:10 Artur:10

Sample Output 2

Artur
Jan

"""

def get_players_and_scores() -> None:
    n = int(input())
    stats = {}

    for _ in range(n):
        values = input().replace(':'," ").split()
        pl1, pl2 = values[0], values[2]
        po1, po2 = int(values[1]), int(values[3])
        
        for p in (pl1,pl2):
            if p not in stats:
                stats[p] = {'totalPoints': 0, 'wins': 0}
        
        stats[pl1]['totalPoints'] += po1
        stats[pl2]['totalPoints'] += po2
        
        if po1 > po2:
            stats[pl1]['wins'] += 1
        elif po2 > po1:
            stats[pl2]['wins'] += 1
        
    sorted_stats = sorted(stats.items(), key = lambda item: (
        -item[1]['wins'],
        -item[1]['totalPoints'],
        item[0]
    ))
            
    for player_id, _ in sorted_stats:
        print(player_id)

if __name__ == "__main__":
    get_players_and_scores()
    
    
