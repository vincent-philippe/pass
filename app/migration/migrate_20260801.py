from migration.base_migration import Migration as BaseMigration

class Migration(BaseMigration):
    def __init__(self):
        super().__init__()
    def describe(self):
        return "Migrate 20260801: Create secret table"
    def up(self):
        self.get_cursor().execute('CREATE TABLE IF NOT EXISTS secret (' \
            'id INTEGER PRIMARY KEY AUTOINCREMENT' \
            ', name TEXT UNIQUE' \
            ', value TEXT' \
            ', type TEXT' \
            ', created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP' \
            ', hash_salt TEXT' \
            ', hash_nonce TEXT' \
            ', hash_tag TEXT' \
            ')'
        )
    def down(self):
        self.get_cursor().execute('DROP TABLE IF EXISTS secret')