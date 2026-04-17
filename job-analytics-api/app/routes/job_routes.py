from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.models.job import Job, db
import pandas as pd

job_bp = Blueprint('jobs', __name__)

@job_bp.route('/jobs', methods=['POST'])
@jwt_required()
def add_job():
    data = request.json
    job = Job(**data)
    db.session.add(job)
    db.session.commit()
    return jsonify({"msg": "Job added"})

@job_bp.route('/jobs', methods=['GET'])
def get_jobs():
    jobs = Job.query.all()
    return jsonify([{
        "id": j.id,
        "title": j.title,
        "company": j.company,
        "location": j.location,
        "salary": j.salary
    } for j in jobs])

@job_bp.route('/jobs/stats', methods=['GET'])
def stats():
    jobs = Job.query.all()
    df = pd.DataFrame([{
        "salary": j.salary,
        "location": j.location
    } for j in jobs])

    if df.empty:
        return jsonify({"msg": "No data"})

    return jsonify({
        "total_jobs": len(df),
        "avg_salary": df["salary"].mean(),
        "jobs_by_location": df["location"].value_counts().to_dict()
    })
