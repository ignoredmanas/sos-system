from sqlalchemy import inspect, text

from extensions import db

# Columns added after the first release; create_all() does not add them
NEW_COLUMNS = [
    ("contacts", "telegram_chat_id", "VARCHAR(32)"),
    ("users", "is_volunteer", "BOOLEAN DEFAULT FALSE"),
    ("users", "volunteer_approved", "BOOLEAN DEFAULT FALSE"),
]


def add_missing_columns():
    inspector = inspect(db.engine)
    for table, column, column_type in NEW_COLUMNS:
        if column not in [c["name"] for c in inspector.get_columns(table)]:
            db.session.execute(text(f"ALTER TABLE {table} ADD COLUMN {column} {column_type}"))
    db.session.commit()
