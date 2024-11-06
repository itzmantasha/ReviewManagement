from app.services.series_service import SeriesService

def main():
    services = SeriesService()  # Initialize the service object
    while True:
        print("\nSelect an option:")
        print("1: Add a new series")
        print("2: Update an existing series")
        print("3: Delete a series")
        print("4: Search for a series")
        print("5: Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            # Gather series data from user input
            series_data = {
                'name': input("Enter the name of the series: "),
                'genre': input("Enter the genre: "),
                'cast_members': input("Enter cast members (comma-separated): ").split(","),
                'director': input("Enter the director: "),
                'seasons': int(input("Enter the number of seasons: ")),
                'description': input("Enter a brief description: "),
                'language': input("Enter the language: "),
                'availability': input("Enter availability (e.g., available, not available): "),
                'release_year': int(input("Enter the release year: ")),
                'country': input("Enter the country: "),
                'duration': input("Enter the duration (e.g., 45 minutes): "),
                'awards': input("Enter any awards (comma-separated): ").split(",")
            }
            services.add_series(series_data)  # Pass the series data to the service function

        elif choice == 2:
            name = input("Enter the name of the series you want to update: ")
            update_data = {}  # Dictionary to hold updated fields

            # Gather any fields the user wants to update
            if input("Update genre? (y/n): ") == 'y':
                update_data['genre'] = input("Enter new genre: ")
            if input("Update cast members? (y/n): ") == 'y':
                update_data['cast_members'] = input("Enter new cast members (comma-separated): ").split(",")
            if input("Update director? (y/n): ") == 'y':
                update_data['director'] = input("Enter new director: ")
            if input("Update number of seasons? (y/n): ") == 'y':
                update_data['seasons'] = int(input("Enter new number of seasons: "))
            if input("Update description? (y/n): ") == 'y':
                update_data['description'] = input("Enter new description: ")
            if input("Update language? (y/n): ") == 'y':
                update_data['language'] = input("Enter new language: ")
            if input("Update availability? (y/n): ") == 'y':
                update_data['availability'] = input("Enter new availability: ")
            if input("Update release year? (y/n): ") == 'y':
                update_data['release_year'] = int(input("Enter new release year: "))
            if input("Update country? (y/n): ") == 'y':
                update_data['country'] = input("Enter new country: ")
            if input("Update duration? (y/n): ") == 'y':
                update_data['duration'] = input("Enter new duration: ")
            if input("Update awards? (y/n): ") == 'y':
                update_data['awards'] = input("Enter new awards (comma-separated): ").split(",")

            services.update_series(name, update_data)  # Pass the name and updated data

        elif choice == 3:
            name = input("Enter the name of the series you want to delete: ")
            services.delete_series(name)  # Use the imported services module directly

        elif choice == 4:
            name = input("Enter the name of the series you want to search for: ")
            result = services.fetch_series_by_name(name)  # Get the result from the service function
            if result:
                print("Series found:", result)
            else:
                print(f"No series found with the name '{name}'.")

        elif choice == 5:
            print("Exiting...")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
