import os
from dotenv import load_dotenv
from pathlib import Path
import sqlalchemy as sa

env_path = Path.cwd() / '.env'
load_dotenv(env_path)
url = os.getenv('DATABASE_URL')
print('DATABASE_URL=', url)
engine = sa.create_engine(url)
with engine.connect() as conn:
    conn.execute(sa.text("ALTER TABLE students ADD COLUMN IF NOT EXISTS role VARCHAR(20) NOT NULL DEFAULT 'student'"))
    conn.commit()
    result = conn.execute(sa.text("select column_name, data_type, is_nullable, column_default from information_schema.columns where table_name='students' order by ordinal_position"))
    for row in result:
        print(f'{row[0]} {row[1]} {row[2]} {row[3]}')
