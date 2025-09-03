from faker import Faker

class Player:
    def __init__(self, name:str, age:int):
        self.name = name
        self.age = age


def create_list_of_players(number_of_players:int) -> list[Player]:
    f = Faker()
    players = []
    for i in range(number_of_players):
        name = f.name()
        age = f.random_int(1, 120)
        players.append(Player(name=name, age=age))

    return players

def get_oldest(players:list[Player]) -> Player:

    oldest = players[0]

    for player in players[1:]:
        if player.age > oldest.age:
            oldest = player

    return oldest

def get_youngest(players:list[Player]) -> Player:

    youngest = players[0]

    for player in players[1:]:
        if player.age < youngest.age:
            youngest = player

    return youngest

def get_oldest_and_youngest(players:list[Player]) -> tuple[Player]:
    old = get_oldest(players)
    young = get_youngest(players)
    return old, young


# # Create our players
# players = create_list_of_players(100_000)
 
# ########################################################
# old = get_oldest(players)
# young = get_youngest(players)

# print(f"Oldest is {old.name} with an age of {old.age}!")
# print(f"Youngest is {young.name} with an age of {young.age}")

# ########################################################
# old, young = get_oldest_and_youngest(players)

# print(f"Oldest is {old.name} with an age of {old.age}!")
# print(f"Youngest is {young.name} with an age of {young.age}")

# ########################################################

def kalkylator(operator:str, *args):
    """Vi tar in en godtycklig operator och utför den på alla agrumenteten"""
    summa = 0

    if operator == "-":

        for arg in args:
            summa -= arg

    if operator == "+":

        for arg in args:
            summa += arg

    return summa

def summera_antal_tal(*talen):
    summa = 0
    for tal in talen:
        summa += tal

    return summa

print(summera_antal_tal(3, 4, 1, 8, 9))

print(kalkylator("+", 2, 3, 3, 10, -18))

print("hejsa", 5, Player("Kalle", 22), 34.232)


def print_name_and_age(**kwargs):
    for key, val in kwargs.items():
        print(key, val)

print_name_and_age(Sebastian=23, Kalle=88, Lisa=34)


skriva_ut_i_terminalen = print

skriva_ut_i_terminalen("Hejsan från en annan citizen!")

def funcA(a):
    print(a)

def funcB(a, b):
    print(a + b)
    return a + b

hej = 98

p = Player("Kalle", 22)
p()

# def apply_func(func):
#     for key, val in func.items():
#         key(*val)

# something = {funcA: "hej",
#              funcB: (2, 6)}

# apply_func(something)