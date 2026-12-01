moves = {
        'A': 'rock',
        'B': 'paper',
        'C': 'scissors',
        'X': 'rock',
        'Y': 'paper',
        'Z': 'scissors'
        }
score = {
        'rock': 1,
        'paper': 2,
        'scissors': 3,
        ('rock','rock'): 3,
        ('paper','paper'): 3,
        ('scissors','scissors'): 3,
        ('rock','paper'): 6,
        ('rock','scissors'): 0,
        ('paper', 'rock'): 0,
        ('paper', 'scissors'): 6,
        ('scissors', 'rock'): 6,
        ('scissors', 'paper'): 0
        }

p1 = 0
for L in open(0).read().splitlines():
    opp,_,me = L
    opp,me = moves[opp],moves[me]
    p1 += score[me] + score[(opp,me)]
print(p1)
