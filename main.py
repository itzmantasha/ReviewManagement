from methods import create_review, update_review, delete_review, find_review
import uuid
import datetime

def display_menu():
    """Display the menu options."""
    print("\nChoose an operation:")
    print("1. Create a new review entry")
    print("2. Update an existing review entry by name")
    print("3. Delete a review entry by name")
    print("4. Find a review by name")
    print("5. Exit")

def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            # Create a new review
            title = input("Enter title: ")
            content_type = input("Enter content type (Movie/Series/Episode): ")
            rating = float(input("Enter rating (out of 10): "))
            review_text = input("Enter review text: ")
            reviewer = input("Enter reviewer name: ")
            platform = input("Enter platform (e.g., Netflix, Prime Video): ")

            # No need to ask for unique_id, generate using uuid
            unique_id = str(uuid.uuid4())
            
            create_review(title, content_type, rating, review_text, reviewer, platform)
            print(f"Review '{title}' created successfully with ID: {unique_id}!")

        elif choice == '2':
            # Update an existing review by name
            name = input("Enter the title of the review to update: ")
            print("Enter the details to update (leave blank if no update):")
            title = input("Enter new title (optional): ")
            content_type = input("Enter new content type (optional): ")
            rating = input("Enter new rating (optional): ")
            review_text = input("Enter new review text (optional): ")
            platform = input("Enter new platform (optional): ")

            # Create a dictionary with the fields to update
            update_data = {}
            if title: update_data['title'] = title
            if content_type: update_data['content_type'] = content_type
            if rating: update_data['rating'] = float(rating)
            if review_text: update_data['review_text'] = review_text
            if platform: update_data['platform'] = platform
            
            updated = update_review(name, **update_data)
            if updated:
                print(f"Review titled '{name}' updated successfully!")
            else:
                print(f"Review titled '{name}' not found.")

        elif choice == '3':
            # Delete a review entry by name
            name = input("Enter the title of the review to delete: ")
            delete_review(name)
            print(f"Review titled '{name}' deleted successfully!")

        elif choice == '4':
            # Find a review by name
            name = input("Enter the title of the review to find: ")
            review = find_review(name)
            if review:
                print(f"Review found: {review}")
            else:
                print(f"Review titled '{name}' not found.")

        elif choice == '5':
            # Exit the loop
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
