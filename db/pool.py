from sqlalchemy import create_engine
from auth import get_secret

secrets = get_secret()
DATABASE_URL = secrets["TICK_DATA_DATABASE_URI"]
print(DATABASE_URL)
connection_pool = create_engine(DATABASE_URL, pool_size=10, max_overflow=20)