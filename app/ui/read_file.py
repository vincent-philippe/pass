import os

class ReadFileUI:
    def check(self, file_path) -> True|str:
        """
        Check if the file validate expected constraints :
        - File exists and is readable
        - File size is under 10MB        
        
        :param file_path: Path to the file to check
        :return: True|str True if file is valid, error message otherwise
        """
        # Check if file exists and is readable
        if (not os.path.isfile(file_path) or not os.access(file_path, os.R_OK)):
            return "File is not accessible or does not exist"
        # Check file size (max 10MB)
        if os.path.getsize(file_path) > 10 * 1024 * 1024:
            return "File size exceeds 10MB limit"
        
        return True
    def do_read_file(self, file_path) -> str:
        if msg := self.check(file_path) is not True:
            raise ValueError(msg)
        
        with open(file_path, 'r') as file:
            return file.read()