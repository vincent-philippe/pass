from repository.secret_repository import SecretRepository
from ui.controller.menu_controller import MenuController
from ui.read_input import InputUI

if __name__ == "__main__":
    menu = MenuController()
    choice = ''
    while (choice != '3'):
        print("\n".join(menu.get_menu_choices()))
        choice = InputUI().ask("Please enter your choice: ")
        try:
            MenuController().treat_choice_action(choice)
        except ValueError as ve:
            print(f"Error: {ve}")