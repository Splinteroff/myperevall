from sqlalchemy.orm import Session
from database import models


class DatabaseManager:
    def __init__(self, db: Session):
        self.db = db

    def add_pereval(self, pereval_data: dict):
        try:
            # Создаем связанные объекты
            user = models.User(**pereval_data['user'])
            self.db.add(user)
            self.db.flush()  # Получаем ID пользователя

            coords = models.Coords(**pereval_data['coords'])
            self.db.add(coords)
            self.db.flush()

            level = models.Level(**pereval_data['level'])
            self.db.add(level)
            self.db.flush()

            # Создаем перевал
            pereval = models.PerevalAdded(
                beauty_title=pereval_data['beauty_title'],
                title=pereval_data['title'],
                other_titles=pereval_data.get('other_titles', ''),
                connect=pereval_data.get('connect', ''),
                user_id=user.id,
                coords_id=coords.id,
                level_id=level.id
            )
            self.db.add(pereval)
            self.db.commit()
            return pereval.id
        except Exception as e:
            self.db.rollback()
            raise e

    def get_pereval_by_id(self, pereval_id: int) -> dict:
        pereval = self.db.query(models.PerevalAdded).filter(models.PerevalAdded.id == pereval_id).first()
        if not pereval:
            return None

        return {
            "id": pereval.id,
            "status": pereval.status,
            "beauty_title": pereval.beauty_title,
            "title": pereval.title,
            "user": {
                "email": pereval.user.email,
                "fam": pereval.user.fam,
                "name": pereval.user.name,
                "otc": pereval.user.otc,
                "phone": pereval.user.phone
            },
            "coords": {
                "latitude": pereval.coords.latitude,
                "longitude": pereval.coords.longitude,
                "height": pereval.coords.height
            },
            "level": {
                "winter": pereval.level.winter,
                "summer": pereval.level.summer,
                "autumn": pereval.level.autumn,
                "spring": pereval.level.spring
            },
            "images": [{"title": img.title, "img": img.img} for img in pereval.images]
        }

    def update_pereval(self, pereval_id: int, update_data: dict) -> bool:
        try:
            pereval = self.db.query(models.PerevalAdded).filter(
                models.PerevalAdded.id == pereval_id,
                models.PerevalAdded.status == 'new'
            ).first()

            if not pereval:
                return False

            if 'beauty_title' in update_data:
                pereval.beauty_title = update_data['beauty_title']
            if 'title' in update_data:
                pereval.title = update_data['title']
            if 'other_titles' in update_data:
                pereval.other_titles = update_data['other_titles']
            if 'connect' in update_data:
                pereval.connect = update_data['connect']

            self.db.commit()
            return True
        except Exception:
            self.db.rollback()
            return False

    def get_perevals_by_email(self, email: str) -> list:
        perevals = self.db.query(models.PerevalAdded) \
            .join(models.User) \
            .filter(models.User.email == email) \
            .all()
        return [self.get_pereval_by_id(p.id) for p in perevals]