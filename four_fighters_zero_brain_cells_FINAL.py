import random

# ---------------------------- shared data ----------------------------
fighter_roster = []
match_history = []
leaderboard = []
achievements = [
    ["First Blood", "Win your first battle", False],
    ["Flawless Win", "Win without taking any damage", False],
    ["Comeback Kid", "Win after dropping under a quarter of your HP", False],
    ["Brain Cell Found", "Score 250 points or more in one battle", False],
]
game_stats = [0, 0, 0, 0]

enemy_names = ["Sir Cowardly", "Karen the Destroyer", "Bonk Goblin",
               "Wi-Fi Dragon", "Chair Ghost"]
win_messages = [
    "{name} won by accident and is pretending it was the plan.",
    "{name} tripped, fell on the enemy, and called it a combo.",
    "{name} has found one brain cell. It is not sharing.",
]
lose_messages = [
    "{name} was defeated by a very small goblin.",
    "{name} forgot to press attack for three rounds.",
    "{name} blames the lag. There was no lag.",
]



# Prints a horizontal line, for example ==== or ----.
def print_line(length=50, symbol="="):
    print(symbol * length)


# Prints a title between two lines so every screen looks the same.
def print_header(title):
    print()
    print_line()
    print(title.upper().center(50))
    print_line()


# Prints a message with a tag in front, like [OK] or [ERROR].
def print_message(tag, text):
    print("[" + tag + "] " + text)


# Waits until the player presses Enter.
def pause():
    input("\nPress Enter to continue...")


# Cleans a name: removes extra spaces and capitalizes each word.
def format_name(raw_name):
    words = raw_name.strip().split()
    return " ".join(words).title()


# Builds a match ID like B001 from a number.
def make_match_id(number):
    return "B" + str(number).zfill(3)


# Returns a health bar as text, for example [#####.....] 50/100.
def draw_health_bar(current_hp, max_hp, width=10):
    if current_hp < 0:
        current_hp = 0
    filled = current_hp * width // max_hp
    return "[" + "#" * filled + "." * (width - filled) + "] " + str(current_hp) + "/" + str(max_hp)


# Prints one table row, padding every cell to its own column width.
def print_table_row(cells, widths):
    row_text = ""
    for position in range(len(cells)):
        row_text += str(cells[position]).ljust(widths[position])
        if position < len(cells) - 1:
            row_text += " | "
    print(row_text)


# Draws the arena grid. P is the player and E is the enemy.
def draw_arena(player_column, enemy_column, rows=3, columns=10):
    for row in range(rows):
        line = ""
        for column in range(columns):
            if row == 1 and column == player_column:
                line += "P "
            elif row == 1 and column == enemy_column:
                line += "E "
            else:
                line += ". "
        print("  " + line)


# Picks a random funny sentence and puts the fighter name inside it.
def get_random_message(message_list, fighter_name):
    chosen_index = random.randint(0, len(message_list) - 1)
    return message_list[chosen_index].replace("{name}", fighter_name)


# Prints the small summary line shown under the main menu.
def show_status_line():
    best_score = 0
    if len(leaderboard) > 0:
        best_score = leaderboard[0][1]
    print("  Fighters: " + str(len(fighter_roster)) + " | Battles played: "
          + str(game_stats[0]) + " | Best score: " + str(best_score))
    print_line()


# Shows wins, losses, win rate, average score and the favorite fighter.
def view_statistics():
    print_header("Statistics")
    battles = game_stats[0]
    if battles == 0:
        print_message("INFO", "No battles yet. Go lose one first.")
        return
    win_rate = game_stats[1] * 100 // battles
    average_score = game_stats[3] // battles
    favorite_name = ""
    favorite_count = 0
    for fighter in fighter_roster:
        times_used = 0
        for match in match_history:
            if match[1] == fighter[0]:
                times_used += 1
        if times_used > favorite_count:
            favorite_count = times_used
            favorite_name = fighter[0]
    print("  Battles played : " + str(battles))
    print("  Wins / Losses  : " + str(game_stats[1]) + " / " + str(game_stats[2]))
    print("  Win rate       : " + str(win_rate) + "%")
    print("  Average score  : " + str(average_score))
    print("  Favorite       : " + favorite_name + " (" + str(favorite_count) + " battles)")


# Unlocks one achievement by title, but only the first time.
def unlock_achievement(title):
    for achievement in achievements:
        if achievement[0] == title and not achievement[2]:
            achievement[2] = True
            print_message("TROPHY", "Achievement unlocked: " + title)


# Counts how many achievements are unlocked and returns the number.
def count_unlocked_achievements():
    unlocked_count = 0
    for achievement in achievements:
        if achievement[2]:
            unlocked_count += 1
    return unlocked_count


# Shows every achievement with [X] for unlocked and [ ] for locked.
def view_achievements():
    print_header("Achievements")
    for achievement in achievements:
        box = "[ ]"
        if achievement[2]:
            box = "[X]"
        print("  " + box + " " + achievement[0].ljust(18) + achievement[1])
    print("\n  Unlocked " + str(count_unlocked_achievements()) + " of " + str(len(achievements)))


# Asks for text until the player types something that is not empty.
def get_non_empty_text(prompt_text, max_length=20):
    while True:
        text = input(prompt_text).strip()
        if text == "":
            print_message("ERROR", "This cannot be empty.")
        elif len(text) > max_length:
            print_message("ERROR", "Please use " + str(max_length) + " characters or fewer.")
        else:
            return text


# Asks for a whole number between low and high and keeps asking until valid.
def get_number_in_range(prompt_text, low, high):
    while True:
        raw_value = input(prompt_text).strip()
        if raw_value == "":
            print_message("ERROR", "You typed nothing.")
        elif not raw_value.isdigit():
            print_message("ERROR", "Please type a whole number, no letters.")
        elif int(raw_value) < low or int(raw_value) > high:
            print_message("ERROR", "Number must be from " + str(low) + " to " + str(high) + ".")
        else:
            return int(raw_value)


# Asks a yes or no question and returns True for yes.
def ask_yes_no(question):
    while True:
        answer = input(question + " (y/n): ").strip().lower()
        if answer == "y" or answer == "yes":
            return True
        elif answer == "n" or answer == "no":
            return False
        print_message("ERROR", "Please type y or n.")


# Reads a menu choice from 0 up to the highest option.
def get_menu_choice(highest_option):
    prompt_text = "Enter choice (0-" + str(highest_option) + "): "
    return get_number_in_range(prompt_text, 0, highest_option)


# Asks for the player name that goes on the leaderboard.
def get_player_name():
    raw_name = get_non_empty_text("Enter your name for the leaderboard: ", 20)
    return format_name(raw_name)[:12]


# Prints the welcome screen when the program starts.
def show_welcome_screen():
    print_line()
    print("FOUR FIGHTERS, ZERO BRAIN CELLS".center(50))
    print("by NIIS Games: Nice Try!".center(50))
    print_line()
    print("Pick a fighter, fight a goblin, hope for the best.".center(50))


# Prints the main menu with the status line at the bottom.
def show_main_menu():
    print_header("Main Menu")
    print("  [1] Start Battle        [6] Leaderboard")
    print("  [2] Fighter Roster      [7] Statistics")
    print("  [3] Add Fighter         [8] Achievements")
    print("  [4] Search Fighter      [9] How to Play")
    print("  [5] Match History       [0] Exit")
    print_line()
    show_status_line()


# Prints the menu of moves during a battle.
def show_battle_menu(special_uses_left, potions_left):
    print("  [1] Attack   [2] Defend (half damage)")
    print("  [3] Special (" + str(special_uses_left) + " left)   [4] Heal potion (" + str(potions_left) + " left)")


# Prints the three difficulty levels.
def show_difficulty_menu():
    print_header("Choose Difficulty")
    print("  [1] Easy    - weaker enemies")
    print("  [2] Normal  - fair fight")
    print("  [3] Hard    - tough enemies, bonus points")


# Prints the menu for managing fighters.
def show_roster_menu():
    print_header("Fighter Roster")
    print("  [1] View all fighters     [4] Update a fighter")
    print("  [2] Add a fighter         [5] Remove a fighter")
    print("  [3] Search by name        [6] Sort by attack")
    print("  [7] Sort by name A-Z      [0] Back to main menu")
    print_line()


# Explains the rules so anyone can play without help.
def show_how_to_play():
    print_header("How to Play")
    print("  1. Choose a fighter from the roster.")
    print("  2. Each round pick Attack, Defend, Special or Heal.")
    print("  3. Defend halves the damage you take that round.")
    print("  4. Special hits hard but you only get 2 per battle.")
    print("  5. Heal restores 30 HP, but you only get 1 potion.")
    print("  6. Faster wins and more HP left give a higher score.")
    print("  7. Harder difficulty gives bonus points.")
    print("  8. The top 5 scores stay on the leaderboard.")


# Shows every past battle in a report table.
def view_match_history():
    print_header("Match History")
    if len(match_history) == 0:
        print_message("INFO", "No battles have been fought yet.")
        return
    widths = [5, 18, 20, 6, 5, 6]
    print_table_row(["ID", "FIGHTER", "ENEMY", "RESULT", "SCORE", "ROUNDS"], widths)
    print_line(70, "-")
    for match in match_history:
        cells = []
        for field in match:
            cells.append(str(field)[:20])
        print_table_row(cells, widths)


# Shows only the battles of one fighter, found by part of the name.
def search_match_history():
    search_text = get_non_empty_text("Fighter name to look for: ").lower()
    found_count = 0
    for match in match_history:
        if search_text in match[1].lower():
            print_table_row(match, [5, 18, 20, 6, 5, 6])
            found_count += 1
    if found_count == 0:
        print_message("INFO", "No battles found for '" + search_text + "'.")


# Deletes one battle record by its ID, for example B002.
def delete_match_record():
    if len(match_history) == 0:
        print_message("INFO", "There is nothing to delete.")
        return
    wanted_id = get_non_empty_text("Match ID to delete (like B001): ").upper()
    for position in range(len(match_history)):
        if match_history[position][0] == wanted_id:
            match_history.pop(position)
            print_message("OK", "Record " + wanted_id + " deleted.")
            return
    print_message("ERROR", "No record with ID " + wanted_id + ".")


# Runs the match history menu until the player goes back.
def run_history_menu():
    while True:
        view_match_history()
        print("\n  [1] Search by fighter  [2] Delete a record  [0] Back")
        choice = get_menu_choice(2)
        if choice == 0:
            return
        elif choice == 1:
            search_match_history()
        else:
            delete_match_record()
        pause()


# Shows the top scores with their rank.
def view_leaderboard():
    print_header("Leaderboard")
    if len(leaderboard) == 0:
        print_message("INFO", "The leaderboard is empty. Be the first.")
        return
    print_table_row(["RANK", "PLAYER", "SCORE"], [4, 12, 5])
    print_line(30, "-")
    for position in range(len(leaderboard)):
        rank_text = "#" + str(position + 1)
        print_table_row([rank_text, leaderboard[position][0], leaderboard[position][1]], [4, 12, 5])


# Prints the exit screen with a short summary of the session.
def show_goodbye_screen():
    print_header("Thanks for playing")
    print("  Battles played : " + str(game_stats[0]))
    print("  Total score    : " + str(game_stats[3]))
    print("  Achievements   : " + str(count_unlocked_achievements()) + " of " + str(len(achievements)))
    print("\n  Come back when you find a brain cell.")
    print_line()


# Fills the roster with the four starting fighters.
def load_default_fighters():
    fighter_roster.append(["Neda", 100, 16, 6, 28])
    fighter_roster.append(["Sherry", 120, 12, 9, 24])
    fighter_roster.append(["Ibad", 90, 18, 4, 30])
    fighter_roster.append(["Bacha", 80, 20, 3, 35])


# Returns the position of a fighter by name, or -1 if not found.
def find_fighter_index(search_text):
    for position in range(len(fighter_roster)):
        if fighter_roster[position][0].lower() == search_text.strip().lower():
            return position
    return -1


# Shows the whole roster as a table.
def view_roster():
    print_header("All Fighters")
    widths = [2, 18, 4, 4, 4, 4]
    print_table_row(["#", "NAME", "HP", "ATK", "DEF", "SPC"], widths)
    print_line(46, "-")
    for position in range(len(fighter_roster)):
        cells = [position + 1]
        for stat in fighter_roster[position]:
            cells.append(stat)
        print_table_row(cells, widths)


# Adds a new fighter after checking every stat.
def add_fighter():
    print_header("Add Fighter")
    if len(fighter_roster) >= 8:
        print_message("ERROR", "The roster is full. Remove someone first.")
        return
    name = format_name(get_non_empty_text("Fighter name: "))
    if find_fighter_index(name) != -1:
        print_message("ERROR", name + " already exists.")
        return
    hp = get_number_in_range("HP (50-150): ", 50, 150)
    attack = get_number_in_range("Attack (5-25): ", 5, 25)
    defense = get_number_in_range("Defense (1-15): ", 1, 15)
    special = get_number_in_range("Special (15-40): ", 15, 40)
    fighter_roster.append([name, hp, attack, defense, special])
    print_message("OK", name + " joined the roster.")


# Searches fighters by part of a name and shows their stats as bars.
def search_fighter():
    print_header("Search Fighter")
    search_text = get_non_empty_text("Type part of a name: ").lower()
    stat_labels = ["HP ", "ATK", "DEF", "SPC"]
    stat_limits = [150, 25, 15, 40]
    found_any = False
    for fighter in fighter_roster:
        if search_text in fighter[0].lower():
            found_any = True
            print("\n  " + fighter[0])
            for stat_index in range(4):
                bar = draw_health_bar(fighter[stat_index + 1], stat_limits[stat_index], 15)
                print("    " + stat_labels[stat_index] + " " + bar)
    if not found_any:
        print_message("INFO", "No fighter matches '" + search_text + "'.")


# Changes one stat of an existing fighter.
def update_fighter():
    print_header("Update Fighter")
    name = get_non_empty_text("Which fighter? ")
    position = find_fighter_index(name)
    if position == -1:
        print_message("ERROR", "That fighter does not exist.")
        return
    stat_names = ["HP", "Attack", "Defense", "Special"]
    stat_lows = [50, 5, 1, 15]
    stat_highs = [150, 25, 15, 40]
    print("  [1] HP  [2] Attack  [3] Defense  [4] Special")
    stat_choice = get_number_in_range("Which stat to change? ", 1, 4)
    low = stat_lows[stat_choice - 1]
    high = stat_highs[stat_choice - 1]
    prompt_text = "New " + stat_names[stat_choice - 1] + " (" + str(low) + "-" + str(high) + "): "
    new_value = get_number_in_range(prompt_text, low, high)
    fighter_roster[position][stat_choice] = new_value
    print_message("OK", fighter_roster[position][0] + " has been updated.")


# Removes a fighter, but never the last one.
def remove_fighter():
    print_header("Remove Fighter")
    if len(fighter_roster) == 1:
        print_message("ERROR", "You need at least one fighter.")
        return
    name = get_non_empty_text("Which fighter to remove? ")
    position = find_fighter_index(name)
    if position == -1:
        print_message("ERROR", "That fighter does not exist.")
    elif ask_yes_no("Really remove " + fighter_roster[position][0] + "?"):
        removed = fighter_roster.pop(position)
        print_message("OK", removed[0] + " left the roster.")


# Sorts the roster by attack, strongest first, using bubble sort.
def sort_roster_by_attack():
    for outer_pass in range(len(fighter_roster) - 1):
        for position in range(len(fighter_roster) - 1 - outer_pass):
            if fighter_roster[position][2] < fighter_roster[position + 1][2]:
                temporary = fighter_roster[position]
                fighter_roster[position] = fighter_roster[position + 1]
                fighter_roster[position + 1] = temporary
    print_message("OK", "Roster sorted by attack.")


# Sorts the roster alphabetically by name using selection sort.
def sort_roster_by_name():
    for start in range(len(fighter_roster) - 1):
        smallest = start
        for position in range(start + 1, len(fighter_roster)):
            if fighter_roster[position][0].lower() < fighter_roster[smallest][0].lower():
                smallest = position
        temporary = fighter_roster[start]
        fighter_roster[start] = fighter_roster[smallest]
        fighter_roster[smallest] = temporary
    print_message("OK", "Roster sorted by name.")


# Runs the roster menu until the player goes back.
def run_roster_menu():
    while True:
        show_roster_menu()
        choice = get_menu_choice(7)
        if choice == 0:
            return
        elif choice == 1:
            view_roster()
        elif choice == 2:
            add_fighter()
        elif choice == 3:
            search_fighter()
        elif choice == 4:
            update_fighter()
        elif choice == 5:
            remove_fighter()
        elif choice == 6:
            sort_roster_by_attack()
            view_roster()
        else:
            sort_roster_by_name()
            view_roster()
        pause()


# Lets the player pick a fighter for the next battle and returns its position.
def choose_fighter():
    view_roster()
    chosen_number = get_number_in_range("Pick your fighter number: ", 1, len(fighter_roster))
    return chosen_number - 1


# Works out damage from attack and defense, with a little luck added.
def calculate_damage(attack_power, defense_power, defending=False):
    damage = attack_power + random.randint(0, 6) - defense_power
    if defending:
        damage = damage // 2
    if damage < 1:
        damage = 1
    return damage


# Gives a score: winners get points for HP left and speed, losers get a few.
def calculate_score(remaining_hp, rounds, won, difficulty=2):
    if won:
        score = 100 + remaining_hp * 2 - rounds * 5 + (difficulty - 1) * 25
    else:
        score = rounds * 10
    if score < 10:
        score = 10
    return score


# Shows the difficulty menu and returns 1 (easy), 2 (normal) or 3 (hard).
def choose_difficulty():
    show_difficulty_menu()
    return get_number_in_range("Difficulty (1-3): ", 1, 3)


# Picks a random enemy name from the list.
def pick_enemy_name():
    return enemy_names[random.randint(0, len(enemy_names) - 1)]


# Turns a score into a funny ending title.
def get_ending_title(score):
    if score >= 250:
        return "Legend of Zero Brain Cells"
    elif score >= 150:
        return "Professional Button Presser"
    elif score >= 80:
        return "Survived Somehow"
    else:
        return "Brain Cell Not Found"


# Adds one finished battle to the match history list.
def log_match(fighter_name, enemy_name, result, score, rounds):
    match_id = make_match_id(game_stats[0])
    match_history.append([match_id, fighter_name, enemy_name, result, score, rounds])


# Updates the counters used by the statistics screen.
def update_game_stats(won, score):
    game_stats[0] += 1
    if won:
        game_stats[1] += 1
    else:
        game_stats[2] += 1
    game_stats[3] += score


# Sorts the leaderboard from the highest score to the lowest using bubble sort.
def sort_leaderboard():
    for outer_pass in range(len(leaderboard) - 1):
        for position in range(len(leaderboard) - 1 - outer_pass):
            if leaderboard[position][1] < leaderboard[position + 1][1]:
                temporary = leaderboard[position]
                leaderboard[position] = leaderboard[position + 1]
                leaderboard[position + 1] = temporary


# Adds a score to the leaderboard and keeps only the best five.
def add_to_leaderboard(player_name, score):
    leaderboard.append([player_name, score])
    sort_leaderboard()
    while len(leaderboard) > 5:
        leaderboard.pop()


# Checks which achievements the last battle earned.
# lowest_hp is the lowest HP reached during the battle, so healing cannot
# hide damage: a flawless win means HP never dropped at all.
def check_achievements(won, max_hp, lowest_hp, score):
    if won and game_stats[1] == 1:
        unlock_achievement("First Blood")
    if won and lowest_hp == max_hp:
        unlock_achievement("Flawless Win")
    if won and lowest_hp * 4 < max_hp:
        unlock_achievement("Comeback Kid")
    if score >= 250:
        unlock_achievement("Brain Cell Found")


# Handles the player's move and returns the damage dealt to the enemy.
def player_turn(move, attack_power, special_power, enemy_defense, fighter_name):
    if move == 1:
        damage = calculate_damage(attack_power, enemy_defense)
        print_message("HIT", fighter_name + " attacks for " + str(damage) + " damage.")
    elif move == 3:
        damage = calculate_damage(special_power, enemy_defense)
        print_message("SPECIAL", fighter_name + " goes wild for " + str(damage) + " damage!")
    else:
        damage = 0
        print_message("GUARD", fighter_name + " hides behind a chair.")
    return damage


# Plays one full battle from choosing the fighter to saving the result.
def play_battle():
    fighter = fighter_roster[choose_fighter()]
    fighter_name = fighter[0]
    max_hp = fighter[1]
    attack_power = fighter[2]
    defense_power = fighter[3]
    special_power = fighter[4]

    difficulty = choose_difficulty()
    enemy_name = pick_enemy_name()
    enemy_max_hp = 80 + random.randint(0, 40) + (difficulty - 2) * 20
    enemy_attack = 12 + random.randint(0, 8) + (difficulty - 2) * 3
    enemy_defense = 3 + random.randint(0, 5)

    player_hp = max_hp
    enemy_hp = enemy_max_hp
    lowest_hp = max_hp
    special_uses_left = 2
    potions_left = 1
    round_number = 0

    print_header(fighter_name + " vs " + enemy_name)
    while player_hp > 0 and enemy_hp > 0:
        round_number += 1
        distance = round_number
        if distance > 4:
            distance = 4
        print("\n--------------- ROUND " + str(round_number) + " ---------------")
        print(" Player : " + fighter_name.ljust(22) + draw_health_bar(player_hp, max_hp))
        print(" Enemy  : " + enemy_name.ljust(22) + draw_health_bar(enemy_hp, enemy_max_hp))
        draw_arena(distance, 9 - distance)
        show_battle_menu(special_uses_left, potions_left)

        move = get_number_in_range("Your move: ", 1, 4)
        while (move == 3 and special_uses_left == 0) or (move == 4 and potions_left == 0):
            print_message("ERROR", "You have none of that left. Pick another move.")
            move = get_number_in_range("Your move: ", 1, 4)
        if move == 3:
            special_uses_left -= 1
        elif move == 4:
            potions_left -= 1
            player_hp += 30
            if player_hp > max_hp:
                player_hp = max_hp
            print_message("HEAL", fighter_name + " drinks a suspicious potion and feels better.")

        enemy_hp -= player_turn(move, attack_power, special_power, enemy_defense, fighter_name)
        if enemy_hp > 0:
            enemy_damage = calculate_damage(enemy_attack, defense_power, move == 2)
            player_hp -= enemy_damage
            print_message("OUCH", enemy_name + " hits back for " + str(enemy_damage) + " damage.")
        if player_hp < lowest_hp:
            lowest_hp = player_hp

    won = player_hp > 0
    finish_battle(won, fighter_name, enemy_name, player_hp, max_hp, lowest_hp, round_number, difficulty)


# Saves the result of a battle and shows the ending screen.
def finish_battle(won, fighter_name, enemy_name, remaining_hp, max_hp, lowest_hp, rounds, difficulty):
    if remaining_hp < 0:
        remaining_hp = 0
    score = calculate_score(remaining_hp, rounds, won, difficulty)
    result = "LOSS"
    message_list = lose_messages
    headline = "Defeat"
    if won:
        result = "WIN"
        message_list = win_messages
        headline = "Victory"

    update_game_stats(won, score)
    log_match(fighter_name, enemy_name, result, score, rounds)

    print_header(headline)
    print("  " + get_random_message(message_list, fighter_name))
    print("  Score : " + str(score) + "   (difficulty " + str(difficulty) + ")")
    print("  Title : " + get_ending_title(score))
    check_achievements(won, max_hp, lowest_hp, score)
    if won:
        add_to_leaderboard(get_player_name(), score)


# Runs the whole game: shows the main menu until the player chooses Exit.
def main():
    load_default_fighters()
    show_welcome_screen()
    running = True
    while running:
        show_main_menu()
        choice = get_menu_choice(9)
        if choice == 1:
            play_battle()
        elif choice == 2:
            run_roster_menu()
        elif choice == 3:
            add_fighter()
        elif choice == 4:
            search_fighter()
        elif choice == 5:
            run_history_menu()
        elif choice == 6:
            view_leaderboard()
        elif choice == 7:
            view_statistics()
        elif choice == 8:
            view_achievements()
        elif choice == 9:
            show_how_to_play()
        else:
            if ask_yes_no("Really exit?"):
                running = False
        if choice != 0 and choice != 2 and choice != 5:
            pause()
    show_goodbye_screen()

main()
