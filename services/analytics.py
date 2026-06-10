from database.db import get_connection


def get_dashboard_stats():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    # Total Calls
    cursor.execute(
        "SELECT COUNT(*) as total_calls FROM cdr_records"
    )
    total_calls = cursor.fetchone()["total_calls"]

    # Unique Numbers
    cursor.execute("""
        SELECT COUNT(DISTINCT number) as unique_numbers
        FROM (
            SELECT caller as number FROM cdr_records
            UNION
            SELECT receiver as number FROM cdr_records
        ) t
    """)
    unique_numbers = cursor.fetchone()["unique_numbers"]

    # Total Duration
    cursor.execute(
        "SELECT SUM(duration) as total_duration FROM cdr_records"
    )
    duration = cursor.fetchone()["total_duration"]

    # Most Active Caller
    cursor.execute("""
        SELECT caller, COUNT(*) as calls
        FROM cdr_records
        GROUP BY caller
        ORDER BY calls DESC
        LIMIT 1
    """)

    active = cursor.fetchone()

    cursor.close()
    conn.close()

    return {
        "total_calls": total_calls,
        "unique_numbers": unique_numbers,
        "total_duration": duration,
        "most_active": active["caller"] if active else "N/A"
    }
def search_number(phone_number):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT COUNT(*) AS count FROM cdr_records WHERE caller=%s",
        (phone_number,)
    )
    calls_made = cursor.fetchone()["count"]

    cursor.execute(
        "SELECT COUNT(*) AS count FROM cdr_records WHERE receiver=%s",
        (phone_number,)
    )
    calls_received = cursor.fetchone()["count"]

    cursor.execute("""
        SELECT SUM(duration) AS total_duration
        FROM cdr_records
        WHERE caller=%s OR receiver=%s
    """, (phone_number, phone_number))

    duration = cursor.fetchone()["total_duration"] or 0

    cursor.execute("""
        SELECT *
        FROM cdr_records
        WHERE caller=%s OR receiver=%s
        ORDER BY call_date, call_time
    """, (phone_number, phone_number))

    history = cursor.fetchall()

    cursor.close()
    conn.close()

    return {
        "calls_made": calls_made,
        "calls_received": calls_received,
        "total_duration": duration,
        "history": history
    }