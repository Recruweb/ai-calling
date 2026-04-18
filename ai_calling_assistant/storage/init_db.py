from storage.models import Base
from storage.db import engine   # we'll define engine in db.py
Base.metadata.create_all(bind=engine)