from sqlalchemy import create_engine, text
from config.db_config import settings


def add_status_column():
    db_url = f"postgresql://{settings['user']}:{settings['password']}@{settings['host']}:{settings['port']}/{settings['database']}"
    engine = create_engine(db_url)

    with engine.connect() as conn:
        check_query = text("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_name = :table AND column_name = :column
        """)

        result = conn.execute(check_query, {'table': 'pereval_added', 'column': 'status'})

        if not result.fetchone():
            alter_query = text("ALTER TABLE pereval_added ADD COLUMN status VARCHAR(10) DEFAULT 'new'")
            conn.execute(alter_query)
            conn.commit()
            print("✅ Столбец 'status' успешно добавлен")
        else:
            print("ℹ️ Столбец 'status' уже существует")


if __name__ == '__main__':
    add_status_column()