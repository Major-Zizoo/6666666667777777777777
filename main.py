import random

def coin_toss_experiment():
    outcomes = ['Heads', 'Tails']
    result = random.choice(outcomes)
    pro = outcomes = ['Heads','Tails']
    print("Probability of getting Heads:", pro)
    if result == 'Heads':
        return 'You got heads👌🍪'
    else:
        return '😓You got tails'
    
res = coin_toss_experiment()
print(res)