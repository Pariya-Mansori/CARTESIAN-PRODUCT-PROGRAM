from menu_display import display_main_menu, display_operation_menu
from input_handeler import get_menu_choice, get_set_input
from validation import validate_input
from cartesian import calculate_cartesian_product, display_cartesian_product


def run_main_menu():
    display_main_menu()
    while True:
        user_choice = get_menu_choice("Choose an option: ")
        if validate_input(user_choice, valid_options={"1", "2", "3"}):
            return user_choice
        else:
            print("invalid option! try again.")


def run_operation_menu():
    display_operation_menu()
    while True:
        next_action = get_menu_choice("Choose an option: ")
        if validate_input(next_action, valid_options={"1", "2", "3"}):
            return next_action
        else:
            print("invalid option! try again.")


def main():
    while True:
        item = run_main_menu()
        while True:
            if item == "1":
                sets = []
                for set_number in range(1, 3):
                    while True:
                        user_input = get_set_input(set_number)
                        
                        if validate_input(user_input, expected_count=2):
                            user_input = set(user_input.split(","))
                            sets.append(user_input)
                            break
                        else:
                            print("invalid option! try again.")
                result = calculate_cartesian_product(sets[0], sets[1])
                display_cartesian_product(result)

            elif item == "2":
                sets = []
                for set_number in range(1, 4):
                    while True:
                        user_input = get_set_input(set_number)

                        if validate_input(user_input, expected_count=3):
                            user_input = set(user_input.split(","))
                            sets.append(user_input)
                            break
                        else:
                            print("invalid option! try again.")

                result = calculate_cartesian_product(sets[0], sets[1], sets[2])
                display_cartesian_product(result)
                
            elif item == "3":
                exit()

            next_action = run_operation_menu()

            if next_action == "1":
                continue

            elif next_action == "2":
                break

            elif next_action == "3":
                exit()  


if __name__ == "__main__":
    main()
            
