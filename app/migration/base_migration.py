from db.connection import Connection

class Migration:
    def __init__(self):
        self.connection = Connection().get_connection()
    
    def migrate(self, direction):
        with self.connection:
            
            print(self.describe())
            
            if direction == "up":
                self.up()
            elif direction == "down":
                self.down()
            else:
                raise ValueError("Invalid migration direction, must be up or down but ${direction} was given")

    def get_cursor(self):
        return self.connection.cursor()
    
    def describe(self) -> str:
        return "Migrate to " + str(self.__class__.__name__)
    
    def up(self):
        raise ValueError("Migration should at least implement up method")

    def down(self):
        pass