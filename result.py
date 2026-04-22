def get_result(user, computer):
    # Both choices are same -> draw
    if user == computer:
        return "draw"
    
    # All winning conditions for user
    elif ((user == 'STONE' and computer == 'SCISSOR') or (user == 'PAPER' and computer == 'STONE') or (user == 'SCISSOR' and computer == 'PAPER')):
        return "User Wins"
    
    # if above condition fails -> computer wins
    else:
        return "Computer Wins"