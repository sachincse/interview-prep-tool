from flask import Blueprint, request, jsonify
from backend.models import db, Job, Company
from flask_jwt_extended import jwt_required, get_jwt_identity

jobs = Blueprint('jobs', __name__)

@jobs.route('', methods=['POST'])
@jwt_required()
def create_job():
    data = request.get_json()
    required_fields = ['title', 'description', 'company_id']
    
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Missing required fields'}), 400
    
    company = Company.query.get(data['company_id'])
    if not company:
        return jsonify({'error': 'Company not found'}), 404
    
    job = Job(
        title=data['title'],
        description=data['description'],
        company_id=data['company_id'],
        requirements=data.get('requirements')
    )
    
    try:
        db.session.add(job)
        db.session.commit()
        return jsonify({
            'id': job.id,
            'title': job.title,
            'description': job.description,
            'requirements': job.requirements,
            'company_id': job.company_id,
            'company_name': job.company.name
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Could not create job'}), 500

@jobs.route('', methods=['GET'])
def get_jobs():
    company_id = request.args.get('company_id', type=int)
    query = Job.query
    
    if company_id:
        query = query.filter_by(company_id=company_id)
    
    jobs = query.all()
    return jsonify([{
        'id': job.id,
        'title': job.title,
        'description': job.description,
        'requirements': job.requirements,
        'company_id': job.company_id,
        'company_name': job.company.name
    } for job in jobs]), 200

@jobs.route('/<int:job_id>', methods=['GET'])
def get_job(job_id):
    job = Job.query.get_or_404(job_id)
    return jsonify({
        'id': job.id,
        'title': job.title,
        'description': job.description,
        'requirements': job.requirements,
        'company_id': job.company_id,
        'company_name': job.company.name
    }), 200

@jobs.route('/<int:job_id>', methods=['PUT'])
@jwt_required()
def update_job(job_id):
    job = Job.query.get_or_404(job_id)
    data = request.get_json()
    
    if 'title' in data:
        job.title = data['title']
    if 'description' in data:
        job.description = data['description']
    if 'requirements' in data:
        job.requirements = data['requirements']
    if 'company_id' in data:
        company = Company.query.get(data['company_id'])
        if not company:
            return jsonify({'error': 'Company not found'}), 404
        job.company_id = data['company_id']
    
    try:
        db.session.commit()
        return jsonify({
            'id': job.id,
            'title': job.title,
            'description': job.description,
            'requirements': job.requirements,
            'company_id': job.company_id,
            'company_name': job.company.name
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Could not update job'}), 500

@jobs.route('/<int:job_id>', methods=['DELETE'])
@jwt_required()
def delete_job(job_id):
    job = Job.query.get_or_404(job_id)
    
    try:
        db.session.delete(job)
        db.session.commit()
        return jsonify({'message': 'Job deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Could not delete job'}), 500