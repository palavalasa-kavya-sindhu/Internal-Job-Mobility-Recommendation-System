import sqlite3

def view_results():
    conn = sqlite3.connect("internal_jobs.db")
    cur = conn.cursor()

    query = """
    SELECT e.name, j.job_title, r.match_score
    FROM job_recommendations r
    JOIN employee e ON r.employee_id = e.employee_id
    JOIN job_positions j ON r.job_id = j.job_id
    """

    cur.execute(query)
    results = cur.fetchall()

    print("\nFinal Internal Job Recommendations (Fetched from Database):\n")

    for row in results:
        name, job_title, score = row
        print(f"Employee: {name}")
        print(f"Assigned Role: {job_title}")
        print(f"Match Score: {score:.2f}%\n")

    conn.close()

if __name__ == "__main__":
    view_results()
