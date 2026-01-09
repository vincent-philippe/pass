from ui.controller.secret_controller import SecretController
from ui.read_input import InputUI

class MenuController:
    def get_menu_choices(self) -> list[str]:
        """
        Get the list of menu choices.
        
        :return: List of menu choices.
        """
        return [
            "1. Encrypt a message",
            "2. Decrypt a message",
            "3. Exit"
        ]
    def treat_choice_action(self, choice: str) -> str:
        """
        Treat the user's menu choice.
        
        :param choice: The user's choice.
        :return: A message indicating the result of the choice.
        """
        if choice == '1':
            SecretController().encrypt_secret_action()
            print("You chose to encrypt a message.")
        elif choice == '2':
            SecretController().decrypt_secret_action(
                InputUI().ask("Enter the name of the secret to decrypt: "),
                InputUI().get_password("Enter decryption password: ")
            )
            print("You chose to decrypt a message.")
        elif choice == '3':
            print("Exiting the application.")
        else:
            raise ValueError("Invalid choice. Please select a valid option.")