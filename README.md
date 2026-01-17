# Internal Job Mobility Recommendation System

This project recommends suitable internal job positions to employees by
comparing employee skills with job requirements using machine learning.

## Technologies Used
- Python
- SQLite
- TF-IDF Vectorization
- Cosine Similarity (ML)
- VS Code

## How It Works
1. Employee and job data are stored in a relational database
2. Skills are converted into vectors using TF-IDF
3. Cosine similarity is used to find best job match
4. One best position is assigned per employee

## How to Run
pip install -r requirements.txt  
python main.py
