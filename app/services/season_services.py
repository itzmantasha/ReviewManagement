import uuid
import psycopg2
from psycopg2 import sql
from models.season import Season
from daos.season_daos import connect_db

def save_season_data(seasons):
    """Saves season data to the database, with upsert handling."""
    conn = connect_db()
    if conn is None:
        return

    try:
        with conn.cursor() as cursor:
            insert_query = sql.SQL("""
                INSERT INTO chandana (uniqueid, name, number, rating, description, review, link)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (uniqueid) DO UPDATE
                SET name = EXCLUDED.name,
                    number = EXCLUDED.number,
                    rating = EXCLUDED.rating,
                    description = EXCLUDED.description,
                    review = EXCLUDED.review,
                    link = EXCLUDED.link
            """)

            for season in seasons:
                cursor.execute(insert_query, (
                    season['uniqueid'],
                    season['name'],
                    season['number'],
                    season['rating'],
                    season['description'],
                    season['review'],
                    season['link']
                ))
            conn.commit()
            print("Seasons saved to the database successfully.")
    except Exception as e:
        print(f"Error saving season data: {e}")
    finally:
        conn.close()

def load_season_data():
    """Loads all season data from the database."""
    conn = connect_db()
    if conn is None:
        return []

    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM chandana")
            seasons = cursor.fetchall()
            return [dict(zip([desc[0] for desc in cursor.description], row)) for row in seasons]
    except Exception as e:
        print(f"Error loading season data: {e}")
        return []
    finally:
        conn.close()

def add_season():
    """Adds a new season to the database."""
    try:
        # Get user input for season details
        uniqueid = input("Enter uniqueid: ")  # Automatically generate a unique ID
        name = input("Enter season name: ")
        number = int(input("Enter season number: "))
        rating = float(input("Enter rating: "))
        description = input("Enter description: ")
        review = input("Enter review: ")
        link = input("Enter link: ")

        # Create a new Season instance
        new_season = Season(uniqueid, name, number, rating, description, review, link)

        # Save the new season data
        save_season_data([new_season.to_dict()])  # Saves the new season to the database

        print(f"Season '{name}' has been added successfully.")
    except Exception as e:
        print(f"Error adding season: {e}")

def fetch_season_by_name(name):
    """Fetches season details by name."""
    data = load_season_data()
    season_found = [season for season in data if season['name'].lower() == name.lower()]
    if season_found:
        for season in season_found:
            print(season)
    else:
        print(f"No season found with the name '{name}'.")

def update_season(name):
    """Updates a season by searching for its name."""
    data = load_season_data()
    season_to_update = next((season for season in data if season['name'].lower() == name.lower()), None)

    if not season_to_update:
        print(f"No season found with the name '{name}'.")
        return

    # Show current details
    print("Current details:", season_to_update)

    # Gather updated details from the user
    season_to_update['number'] = int(input("Enter new season number: ") or season_to_update['number'])
    season_to_update['rating'] = float(input("Enter new rating: ") or season_to_update['rating'])
    season_to_update['description'] = input("Enter new description: ") or season_to_update['description']
    season_to_update['review'] = input("Enter new review: ") or season_to_update['review']
    season_to_update['link'] = input("Enter new link: ") or season_to_update['link']

    # Save updated season data
    save_season_data([season_to_update])  # Update the season in the database
    print(f"Season '{name}' has been updated.")

def delete_season(name):
    """Deletes a season based on the season name."""
    conn = connect_db()
    if conn is None:
        return  # Exit if connection failed

    try:
        with conn.cursor() as cursor:
            delete_query = sql.SQL("DELETE FROM chandana WHERE name = %s")
            cursor.execute(delete_query, (name,))
            conn.commit()
            print(f"Season '{name}' has been deleted.")
    except Exception as e:
        print(f"Error deleting season: {e}")
    finally:
        conn.close()

# Example usage:
# Uncomment the following lines to test the functions interactively.
# add_season()
# fetch_season_by_name("Example Season Name")
# update_season("Example Season Name")
# delete_season("Example Season Name")
