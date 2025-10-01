from application.db import SessionLocal

class BaseDAO:
    def __init__(self):
        self.db = SessionLocal()

    def add(self, obj):
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def delete(self, obj):
        self.db.delete(obj)
        self.db.commit()

    def get_session(self):
        return self.db
