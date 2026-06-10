import pandas as pd
import hashlib

from database.db import get_connection


def generate_hash(row):
    data = (
        str(row["caller"])
        + str(row["receiver"])
        + str(row["call_date"])
        + str(row["call_time"])
        + str(row["duration"])
        + str(row["tower_id"])
    )

    return hashlib.sha256(data.encode()).hexdigest()


def process_csv(file_path):

    df = pd.read_csv(file_path)

    conn = get_connection()
    cursor = conn.cursor()

    inserted = 0
    duplicates = 0

    for _, row in df.iterrows():

        record_hash = generate_hash(row)

        cursor.execute(
            """
            SELECT id
            FROM cdr_records
            WHERE record_hash=%s
            """,
            (record_hash,)
        )

        existing = cursor.fetchone()

        if existing:
            duplicates += 1
            continue

        cursor.execute(
            """
            INSERT INTO cdr_records
            (
                caller,
                receiver,
                call_date,
                call_time,
                duration,
                call_type,
                tower_id,
                record_hash
            )
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """,
            (
                str(row["caller"]),
                str(row["receiver"]),
                row["call_date"],
                row["call_time"],
                int(row["duration"]),
                str(row["call_type"]),
                str(row["tower_id"]),
                record_hash
            )
        )

        inserted += 1

    conn.commit()

    cursor.close()
    conn.close()

    return {
        "inserted": inserted,
        "duplicates": duplicates
    }