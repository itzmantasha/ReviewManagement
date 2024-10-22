from create_episode import create_episode
from update_episode import update_episode
from delete_episode import delete_episode
from find_episode import find_episode

def main():
    while True:
        print("\nOptions:")
        print("1. Create a new episode")
        print("2. Update an existing episode")
        print("3. Delete an episode")
        print("4. Find an episode")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            create_episode()
        elif choice == '2':
            update_episode()
        elif choice == '3':
            delete_episode()
        elif choice == '4':
            find_episode()
        elif choice == '5':
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()