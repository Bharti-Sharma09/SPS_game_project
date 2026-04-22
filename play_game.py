import random              # For generating random computer choice
import utils               # To access available choices
from result import get_result

def play():
    user = input("Enter STONE/PAPER/SCISSOR :").strip().upper()

    if user not in utils.choices:
        print("Invalid choice")
        return
    
    computer = random.choice(utils.choices)
    print(f"Computer chose : {computer}")
    result = get_result(user, computer)
    print(f"Result : {result}")
