def draw_board (spots):
    print(f"| {spots[0]} | {spots[1]} | {spots[2]} |")
    print("|---|---|---|")  
    print(f"| {spots[3]} | {spots[4]} | {spots[5]} |")
    print("|---|---|---|")  
    print(f"| {spots[6]} | {spots[7]} | {spots[8]} |")

def check_turn(turn):
    if turn % 2 == 0:  # Player 1's turn
        return 'X'
    else:  # Player 2's turn
        return 'O'


def check_for_win(spots):
    # Horizontal
    if (spots[0] == spots[1] == spots[2])\
        or (spots[3] == spots[4] == spots[5])\
        or (spots[6] == spots[7] == spots[8]):
        return True
    # Vertical
    elif (spots[0] == spots[3] == spots[6])\
        or (spots[1] == spots[4] == spots[7])\
        or (spots[2] == spots[5] == spots[8]):
        return True
    # Diagonal
    elif (spots[0] == spots[4] == spots[8])\
        or (spots[2] == spots[4] == spots[6]):
        return True
    else:
        return False

def check_for_tie(spots):
    return all(spot in ['X', 'O'] for spot in spots)




