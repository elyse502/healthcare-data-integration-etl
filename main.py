from src.database.init_db import create_database


def main():
    create_database()
    print("Database schema created successfully.")


if __name__ == "__main__":
    main()