import sqlite3

def connect_db():
    return sqlite3.connect("internal_jobs.db")

def create_tables():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS employee (
        employee_id INTEGER PRIMARY KEY,
        name TEXT,
        skills TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS job_positions (
        job_id INTEGER PRIMARY KEY,
        job_title TEXT,
        required_skills TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS job_recommendations (
        employee_id INTEGER,
        job_id INTEGER,
        match_score REAL
    )
    """)

    conn.commit()
    conn.close()

def insert_sample_data():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("DELETE FROM employee")
    cur.execute("DELETE FROM job_positions")
    cur.execute("DELETE FROM job_recommendations")

    employees = [
        (1, "Kavya", "python machine learning data analysis sql"),
        (2, "Anil", "java spring backend sql"),
    ]

    jobs = [
        (101, "Data Scientist", "python machine learning statistics data analysis"),
        (102, "Backend Developer", "java spring backend sql"),
        (103, "Business Analyst", "data analysis sql excel")
    ]

    cur.executemany("INSERT INTO employee VALUES (?, ?, ?)", employees)
    cur.executemany("INSERT INTO job_positions VALUES (?, ?, ?)", jobs)

    conn.commit()
    conn.close()
