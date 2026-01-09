from migration import migrate_20260801
import sys
def run_migrations(direction: str):
    migrations = [
        migrate_20260801.Migration(),
    ]
    for migration in migrations:
        migration.migrate(direction)

if __name__ == "__main__":
    direction = sys.argv[1] if len(sys.argv) > 1 else None
    
    if direction not in ('up', 'down'):    
        while (direction := input("" \
            "This will run all database migrations choose up/down"
            "\n\t- up to apply migration"
            "\n\t- down to rollback the migration"
            "\nYour choice: "
        "")) not in ('up', 'down'):
            pass
    run_migrations(direction)