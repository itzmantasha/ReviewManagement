from ..utils.utility import connect_db
from ..daos.dbinteract import load_data, save_data
from psycopg2 import sql

def add_series(series_data):
    """Add a new series to the database or save it to db.json if DB is unavailable."""
    try:
        # Extracting series data from the dictionary
        name = series_data['name']
        genre = series_data['genre']
        cast_members = series_data['cast_members']
        director = series_data['director']
        seasons = series_data['seasons']
        description = series_data['description']
        language = series_data['language']
        availability = series_data['availability']
        release_year = series_data['release_year']
        country = series_data['country']
        duration = series_data['duration']
        awards = series_data['awards']

        # Here you would typically connect to the database and save the series
        conn = connect_db()
        if conn is None:
            # If the connection fails, save data to db.json instead
            series_list = load_data('db.json')
            series_list.append(series_data)
            save_data(series_list, 'db.json')
            print(f"Series '{name}' has been saved to db.json.")
            return

        with conn.cursor() as cursor:
            insert_query = sql.SQL("""
                INSERT INTO fseries (name, genre, cast_members, director, seasons, description, language, availability, release_year, country, duration, awards)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """)
            cursor.execute(insert_query, (name, genre, cast_members, director, seasons, description, language, availability, release_year, country, duration, awards))
            conn.commit()
            print(f"Series '{name}' has been added to the database.")

    except Exception as e:
        print(f"Error adding series: {e}")
    finally:
        if conn:
            conn.close()
