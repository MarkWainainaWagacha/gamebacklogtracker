import sys
from app.db import init_db, session
from app.models import Game, Genre, Platform

def main():
    init_db()
    print("Welcome to Game Backlog Tracker!")
    
    while True:
        print("\nOptions:")
        print("1. Add Game")
        print("2. List Games")
        print("3. Update Game Status")
        print("4. Delete Game")
        print("5. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            add_game()
        elif choice == "2":
            list_games()
        elif choice == "3":
            update_game_status()
        elif choice == "4":
            delete_game()
        elif choice == "5":
            print("Goodbye!")
            sys.exit()
        else:
            print("Invalid choice, try again.")

def add_game():
    title = input("Game Title: ")
    genre_name = input("Genre: ")
    platform_name = input("Platform: ")

    genre = session.query(Genre).filter_by(name=genre_name).first()
    if not genre:
        genre = Genre(name=genre_name)
        session.add(genre)
    
    platform = session.query(Platform).filter_by(name=platform_name).first()
    if not platform:
        platform = Platform(name=platform_name)
        session.add(platform)

    game = Game(title=title, genre=genre, platform=platform)
    session.add(game)
    session.commit()
    print(f"Added '{title}' to backlog!")

def list_games():
    games = session.query(Game).all()
    if not games:
        print("No games in backlog yet.")
    for game in games:
        print(f"{game.id}: {game.title} ({game.genre.name} - {game.platform.name}) Status: {game.status}")

def update_game_status():
    game_id = int(input("Enter Game ID to update: "))
    game = session.query(Game).get(game_id)
    if game:
        new_status = input("New Status (Not Started / Playing / Completed): ")
        game.status = new_status
        session.commit()
        print("Status updated!")
    else:
        print("Game not found.")

def delete_game():
    game_id = int(input("Enter Game ID to delete: "))
    game = session.query(Game).get(game_id)
    if game:
        session.delete(game)
        session.commit()
        print("Game deleted.")
    else:
        print("Game not found.")

if __name__ == "__main__":
    main()
