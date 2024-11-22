from models.seasons import Season
from models.seasons import Season
from daos.seasons_dao import SeasonsDAO

class SeasonsService:
    def __init__(self, dao=None):
        self.dao = dao or SeasonsDAO()

    def add_season(self, season_data):
        season = Season(**season_data)
        self.dao.add_season(season)
        return season.season_id

    def get_season(self, season_id):
        return self.dao.get_season(season_id)

    def get_all_seasons(self):
        return self.dao.get_all_seasons()

    def delete_season(self, season_id):
        self.dao.delete_season(season_id)

    def update_season(self, season_id, season_data):
        return self.dao.update_season(season_id, season_data)
