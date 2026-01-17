import sqlite3
from database import create_tables, insert_sample_data
from recommender import recommend_job

def fetch_data():
    conn = sqlite3.connect("internal_jobs.db")
    cur = conn.cursor()

    cur.execute("SELECT employee_id, name, skills FROM employee")
    employees = cur.fetchall()

    cur.execute("SELECT job_id, job_title, required_skills FROM job_positions")
    jobs_raw = cur.fetchall()

    jobs = []
    for job in jobs_raw:
        jobs.append({
            "job_id": job[0],
            "job_title": job[1],
            "required_skills": job[2]
        })

    conn.close()
    return employees, jobs

def save_recommendation(employee_id, job_id, score):
    conn = sqlite3.connect("internal_jobs.db")
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO job_recommendations VALUES (?, ?, ?)",
        (employee_id, job_id, score)
    )

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
    insert_sample_data()

    employees, jobs = fetch_data()

    print("\nInternal Job Recommendations:\n")

    for emp in employees:
        emp_id, name, skills = emp
        best_job, score = recommend_job(skills, jobs)
        save_recommendation(emp_id, best_job["job_id"], score)

        print(f"Employee: {name}")
        print(f"Assigned Role: {best_job['job_title']}")
        print(f"Match Score: {score:.2f}%\n")
