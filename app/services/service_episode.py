from dao_episode import dao_create_episode, dao_delete_episode, dao_find_episode, dao_update_episode

# Service function to create a new episode
def create_episode(data):
    episode_uuid = dao_create_episode(data)
    return {"episode_uuid": episode_uuid}, 201

# Service function to delete an episode by its UUID
def delete_episode(episode_uuid):
    dao_delete_episode(episode_uuid)
    return {"message": "Episode deleted successfully"}, 200

# Service function to find an episode by its UUID
def find_episode(episode_uuid):
    episode = dao_find_episode(episode_uuid)
    if episode:
        return episode, 200
    else:
        return {"message": "Episode not found"}, 404

# Service function to update an existing episode by UUID
def update_episode(episode_uuid, data):
    dao_update_episode(episode_uuid, data)
    return {"message": "Episode updated successfully"}, 200
