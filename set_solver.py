"""
Set is a visual matching card game wherein cards have 4 properties each with 3 variations
Shape: the type of shape (oval, diamond, squiggle)
Filling: the type of filling on the shape (empty, slashes, filled)
Color: the type of color applied to the shape and filling (orange, green, purple)
Number: the number of shapes on the card (1, 2, 3), all the shapes are the same on a single card

there is a card for each permuation of these 3 variations in these 4 categories.

To play a game of set you first shuffle, draw, and arrange the cards into a 4x3 grid
[[1, 2, 3]
[4, 5, 6]
[7, 8, 9]
[10, 11, 12]]

Your goal is to finish the game with more sets than the opponents, here is what qualifies as a set:
- A set is 3 cards
- For each property of those 3 cards, the variations must all be the same OR all different
For example:
- each card has 3 filled in ovals, but one card is orange, one is green, and one is purple (there are no repeated cards, so all of them being the same color would be impossible)
- one card has a filled in diamond, the other has 2 filled in ovals, the third has 3 filled in squiggles, all 3 cards are the same color (it would also be okay if they were all DIFFERENT colors)
- one card is an empty diamond, the other is 2 filled in ovals, the third has 3 slashed squiggles, all 3 are different colors.

Once you have noticed a set in 4x3 grid, you call out "set!" and select the cards you think make the set, if you're right, remove those 3 cards, and place them on your side, and replace them with 3
cards from the top of the deck. If a set can't be made with the current grid, remove 3 cards (at random) and replace them with cards from the top of the deck. Continue until the deck is empty, and no more
sets can be made.
"""
import random
class set_card:
    def __init__(self, shape, filling, color, number):
        self.shape = shape
        self.filling = filling
        self.color = color
        self.number = number
    def print_card(self):
        print("Shape: ", self.shape, " Color: ", self.color, " Filling: ", self.filling, " Number: ", self.number)
#returns true if is a valid set
def is_set(a: set_card, b: set_card, c: set_card):
    #first check shape
    if (a.shape == b.shape):
        if (b.shape != c.shape):
            return False
    elif (a.shape == c.shape or b.shape == c.shape):
        return False
    #second check Color
    if (a.color == b.color):
        if (b.color != c.color):
            return False
    elif (a.color == c.color or b.color == c.color):
        return False
    #third check filling
    if (a.filling == b.filling):
        if (b.filling != c.filling):
            return False
    elif (a.filling == c.filling or b.filling == c.filling):
        return False
    #finally check number
    if (a.number == b.number):
        if (b.number != c.number):
            return False
    elif (a.number == c.number or b.number == c.number):
        return False
    #One set (get it) of if elif statements will either return false or guarantee:
    #all variations on that property are the same or all different
    #The first if checks if the a and b share the same variation, then if True check b and c, if b and c are different it can't be a set
    #if the first if fails, the elif checks if a or b shares c's variation, if true, it can't be a set, if the block is passed all variations must be the same or different
    return True 

#returns an array of set cards for each permutation
def build_set_deck():
    deck = []
    for shape in ["oval", "diamond", "squiggle"]:
        for filling in ["empty", "slashes", "filled"]:
            for color in ["orange", "green", "purple"]:
                for number in [1, 2, 3]:
                    card = set_card(shape, filling, color, number)
                    deck.append(card)
    return deck
def shuffle_deck(deck):
    random.shuffle(deck)
    return deck
def build_set_board(deck):
    board = []
    for i in range(0, 4):
        row = []
        for j in range(0, 3):
            #remember for python [-1] is the top of our stack
            row.append(deck.pop())
        board.append(row)
    return board
#check a 4x3 board for sets, stop and return the indexes if a set is found, else return None
def check_board(board):
    """I can't imagine an algorithm that would be more efficient than
    simply trying each permuation of 3 cards, this solution does not scale, but the board only has 12 cards"""
    for i in range (0, 4):
        for j in range(0, 3):
            card_a = board[i][j]
            for x in range (i, 4):
                for y in range (0, 3):
                    if (x == i and y <= j):
                        continue
                    else:
                        card_b = board[x][y]
                        for a in range(y, 4):
                            for b in range(0, 3):
                                if (a == x and b <= y):
                                    continue
                                else:
                                    card_c = board[a][b]
                                    if (is_set(card_a, card_b, card_c)):
                                        print("set!")
                                        return((i, j), (x, y), (a, b))
    #No sets were found return None
    return None
if __name__ == "__main__":
    #Test deck building and shuffling really quick
    deck = build_set_deck()
    deck[0].print_card()
    deck[-1].print_card()
    deck = shuffle_deck(deck)
    deck[0].print_card()
    deck[-1].print_card()
    #Test set checking
    card_a = set_card("oval", "empty", "orange", 1)
    card_b = set_card("diamond", "empty", "orange", 2)
    card_c = set_card("squiggle", "empty", "orange", 3)
    card_d = set_card("oval", "empty", "orange", 3)
    #return true
    print(is_set(card_a, card_b, card_c))
    #return false
    print(is_set(card_a, card_b, card_d))
    #Build game board
    print(len(deck))
    board = build_set_board(deck)
    print(len(deck))
    board[0][0].print_card()
    board[0][1].print_card()
    solution = check_board(board)
    if (solution is not None):
        card_a = board[solution[0][0]][solution[0][1]]
        card_b = board[solution[1][0]][solution[1][1]]
        card_c = board[solution[2][0]][solution[2][1]]
        card_a.print_card()
        card_b.print_card()
        card_c.print_card()