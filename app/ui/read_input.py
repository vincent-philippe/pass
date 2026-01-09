from ui.read_file import ReadFileUI
import os
import getpass

class InputUI:
    def ask(self, question) -> str:
        """
        Ask a question and return the user's input.
        """
        return input(question)
    def get_password(self, prompt: str) -> str:
        """
        Input a password with safety (no echo).
        """
        return getpass.getpass(prompt)
    def input_message(self) -> str:
        """
        Allow input a message or a file path to read the message from.
        
        :raises ValueError: If file reading fails, it's a constraint violation.
        :return: The input message, or the content of the file.
        """
        message = self.ask("Enter your message (or path to file): ")
        # if the message is a file path, read the file content
        if (os.path.isfile(message)):
            message = ReadFileUI().do_read_file(message)
        return message