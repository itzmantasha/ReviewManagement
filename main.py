from app.services import services  # Ensure you have the correct import path for your services


def main():
    while True:
        print("\nSelect an option:")
        print("1: Add a new season")
        print("2: Update an existing season")
        print("3: Delete a season")
        print("4: Search for a season")
        print("5: Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 5.")
            continue  # Go back to the start of the loop

        if choice == 1:
            services.add_season()
        elif choice == 2:
            name = input("Enter the name of the season you want to update: ")
            services.update_season(name)
        elif choice == 3:
            name = input("Enter the name of the season you want to delete: ")
            services.delete_season(name)
        elif choice == 4:
            name = input("Enter the name of the season you want to search for: ")
            services.fetch_season_by_name(name)
        elif choice == 5:
            print("Exiting...")
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
