from collections import namedtuple
import random

Card = namedtuple('Card', ['rank', 'suit'])


class FrenchDesk():
    suits = 'spades diamonds clubs hearts'.split()
    ranks = [x for x in range(1, 11)] + ['J', 'Q', 'K', 'A']

    def __init__(self):
        self.card = [Card(rank, suit) for suit in self.suits for rank in self.ranks]

    def __len__(self):
        return len(self.card)

    def __getitem__(self, position):
        return self.card[position]


deck = FrenchDesk()
print(random.choice(deck))
