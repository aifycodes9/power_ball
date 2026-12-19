import random

user_total_prize = 0
user_prize_money = 0

prize_dict = {
    (0,1): 4,
    (1,0): 0, # not valid powerball scoring
    (1,1): 4,
    (2,0): 0, # not valid powerball scoring
    (2,1): 7,
    (3,0): 7,
    (3,1): 100,
    (4,0): 100,
    (4,1): 50000,
    (5,0): 1000000,
    (5,1): "Grand - Prize $$$$$$"
}

# get white balls for player / computer  - randomly generated
def white_balls():
    set_white = set()
    set_size = 5
    for i in range(set_size):
        value = random.randint(1,69)
        if value not in set_white and len(set_white) < set_size+1:  ### Likely cause a bug - more or less white balls
            set_white.add(value)
    return set_white


# get red ball for player / computer - randomly generated
def red_ball():
    redball = random.randint(1, 26)
    return redball


# get white and red balls for Lottery - randomly generated {Wining Number}
def powerball_numbers():
    power_white = white_balls()
    power_red = red_ball()

    power_lotto_numbers = {"White": 0, "Red": 0,}
    power_lotto_numbers["White"] = power_white
    power_lotto_numbers["Red"] = power_red
    return power_lotto_numbers

# compare the playners number to the winning numbers
def get_prize_conmbo(usr_lott, win_lott):
    whites = 0
    reds = 0
    user_tuple = ()
    print(f"in get_prize_combo - usr_lotto -  {usr_lott}")
    print(f"in get_prize_combo - win_lotto -  {win_lott}")
    # print(type(usr_lott))
    # print(usr_lott)
    if isinstance(usr_lott, dict):
        # print("it is a dictionary")
        for key, value in usr_lott.items():
            if key == "White":
                for x in value:
                    print(f"x - {x}  | {win_lott['White']}")
                    if x in win_lott["White"]:
                        whites += 1
                        print("white ball match seen")
            if key == "Red":
                print(f"user_red - {usr_lott["Red"]}   | main red - {win_lott["Red"]}")
                if usr_lott["Red"] == win_lott["Red"]:
                    reds += 1
                    print("red ball match seen")
    # for value in usr_lott:
    #     print(value)
    # print(f"in get_prize_combo - win_lotto - {win_lott}")
    # print(type(win_lott))
    # print(win_lott)
    # if isinstance(win_lott, dict):
    #     print("it is a dictionary")
    #     for key, value in win_lott.items():
    #         print(f"\t{key} - {value}")
    # for value in win_lott:
    #     print(value)
    #     if key == "White":
    #         for x in value:
    #             if x in win_lott["White"]:
    #                 whites += 1
    #     if key == "Red":
    #         if usr_lott["Red"] == win_lott["Red"]:
    #             reds += 1
    user_tuple = (whites,reds)
    print(f"in function - Tuple value ==> {user_tuple}")
    return user_tuple

def get_lotto_prize(combo_tuple):
    global user_prize_money
    global user_total_prize
    print(f"in prize function - Tuple value ==> {combo_tuple}")
    for key, value in prize_dict.items():
        # print(f"{key} - {combo_tuple}")
        if combo_tuple == key:
            user_prize_money = prize_dict[key]
            print(f"\tYOU WIN!!! - ${user_prize_money}")
            user_total_prize += user_prize_money



# display the numbers
def display_number(dict_value):
    for key, value in dict_value.items():
        if key == "White":
            print(f"\t{key} Balls:", end= " ")
            for i in value:
                print(f"{i}", end= "  | ")
        if key == "Red":
            print(f"\t{key} Ball:", value)



def welcome_message():
    user_list = ["1","2"]
    user_choice = ""
    while user_choice not in user_list:
        print("Welcome to the Powerball Game!")
        print("===============================")
        user_choice = input("""\n\t1. Pick balls myself \n\t2. Allow computer pick the balls \n\tSelect [1] or [2]: """)
    return user_choice


def isValidNumber(user_choice):
    try:
        usr_int = int(user_choice)
        return True
    except ValueError:
        return False

def isValidWhiteNumber(num):
    if num >= 1 and num <= 69:
        return True # num
    else:
        return False # print Error message


def isValidRedNumber(num):
    if num >= 1 and num <= 26:
        return True # num
    else:
        return False # print Error message


def get_user_white_balls():
    # get number
    # check if it an integer
    # check if it is in range 1 - 69
    set_usr_white = set()
    count_x = 0
    usr_read = True
    print("Enter a number between 1 and 69 inclusive, for each white ball")
    print("You can not select same number twice")
    while usr_read:
        value = input(f"White Ball {count_x+1}: ")
        if isValidNumber(value):
            value = int(value)
            if isValidWhiteNumber(value):
                if value not in set_usr_white:
                    set_usr_white.add(value)
                    count_x += 1
                    if count_x  == 5:
                        usr_read = False
                else:
                    print(f"\tError: The number has already been selected")
                    usr_read = True
                    continue
            else:
                print(f"\tError: The input is not in the range 1 to 69.")
                usr_read = True
                continue
        else:
            print(f"\tError: The input is not a number.")
            usr_read = True
            continue

    return set_usr_white


def get_user_red_balls():
    # get number
    # check if it an integer
    # check if it is in range 1 - 26
    usr_red_num = 0
    count_x = 0
    usr_read = True
    print("Enter a number between 1 and 26 inclusive, for the red ball")
    print("You can select a number you had earlier selected for White balls")
    while usr_read:
        value = input(f"Red Ball: ")
        if isValidNumber(value):
            value = int(value)
            if isValidRedNumber(value):
                usr_red_num = value
                usr_read = False
            else:
                print(f"\tError: The input is not in the range 1 to 26.")
                usr_read = True
                continue
        else:
            print(f"\tError: The input is not a number.")
            usr_read = True
            continue

    return usr_red_num



def get_user_balls():
    usr_lotto = {"White": 0, "Red": 0,}
    five_white = get_user_white_balls()
    one_red = get_user_red_balls()

    usr_lotto["Red"] = one_red
    usr_lotto["White"] = five_white
    return usr_lotto

# get white & red balls for player - randomly generated (add the number to get a dictionary
def get_player_balls():
    white_5 = white_balls()
    red_1 = red_ball()
    all_balls = {"White": 0, "Red": 0,}
    all_balls["White"] = white_5
    all_balls["Red"] = red_1

    return all_balls



#Main Program
play_game = True
while play_game:
    power_balls_num = powerball_numbers()
    user_result = welcome_message()
    if user_result == "1":
       user_inpt_balls = get_user_balls()
       # print(user_inpt_balls)
       # display_number(user_inpt_balls)
       print()
       # print(power_balls_num)
       # display_number(power_balls_num)
       # print(type(user_inpt_balls))
       # print(type(power_balls_num))
       tup_user = get_prize_conmbo(user_inpt_balls, power_balls_num)
       print(tup_user)
       if tup_user != (0,0):
           get_lotto_prize(tup_user)
       else:
           pass
    elif user_result == "2":
        num_games = int(input("How many games would you like to play? "))
        for game in range(num_games):
            power_balls_num = powerball_numbers()
            user_comp_balls = get_player_balls()
            # print(user_comp_balls)
            # display_number(user_comp_balls)
            print()
            # print(power_balls_num)
            # display_number(power_balls_num)
            # print(type(user_comp_balls))
            # print(type(power_balls_num))
            tup_user = get_prize_conmbo(user_comp_balls, power_balls_num)
            print(tup_user)
            if tup_user != (0, 0):
                get_lotto_prize(tup_user)
            else:
                pass
            print()
            print()
    usr_play = input("Play Again? (y/n): ").lower()
    if usr_play == "y":
        print()
        print()
        print()
        play_game = True
        power_balls_num = 0
        user_inpt_balls = 0
        user_comp_balls = 0
        # continue
    else:
        print()
        print()
        play_game = False



print("Thank you for playing!")
