from utility import load_data_from_json, save_data_to_json

def delete_episode():
    episode_id = int(input("Enter episode ID to delete: "))
    episodes = load_data_from_json("episodes.json")
    episodes = [episode for episode in episodes if episode['episode_id'] != episode_id]
    save_data_to_json(episodes, "episodes.json")
    print("Episode deleted successfully.")