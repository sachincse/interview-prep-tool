from flask import Blueprint, request, jsonify
from backend.models import db, Company
from flask_jwt_extended import jwt_required

companies = Blueprint('companies', __name__)

@companies.route('', methods=['POST'])
@jwt_required()
def create_company():
    data = request.get_json()
    
    if 'name' not in data:
        return jsonify({'error': 'Company name is required'}), 400
    
    company = Company(
        name=data['name'],
        description=data.get('description'),
        website=data.get('website')
    )
    
    try:
        db.session.add(company)
        db.session.commit()
        return jsonify({
            'id': company.id,
            'name': company.name,
            'description': company.description,
            'website': company.website
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Could not create company'}), 500

@companies.route('', methods=['GET'])
def get_companies():
    companies = Company.query.all()
    return jsonify([{
        'id': c.id,
        'name': c.name,
        'description': c.description,
        'website': c.website
    } for c in companies]), 200

@companies.route('/<int:company_id>', methods=['GET'])
def get_company(company_id):
    company = Company.query.get_or_404(company_id)
    return jsonify({
        'id': company.id,
        'name': company.name,
        'description': company.description,
        'website': company.website,
        'jobs': [{
            'id': job.id,
            'title': job.title,
            'description': job.description
        } for job in company.jobs]
    }), 200

@companies.route('/<int:company_id>', methods=['PUT'])
@jwt_required()
def update_company(company_id):
    company = Company.query.get_or_404(company_id)
    data = request.get_json()
    
    if 'name' in data:
        company.name = data['name']
    if 'description' in data:
        company.description = data['description']
    if 'website' in data:
        company.website = data['website']
    
    try:
        db.session.commit()
        return jsonify({
            'id': company.id,
            'name': company.name,
            'description': company.description,
            'website': company.website
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Could not update company'}), 500

@companies.route('/<int:company_id>', methods=['DELETE'])
@jwt_required()
def delete_company(company_id):
    company = Company.query.get_or_404(company_id)
    
    try:
        db.session.delete(company)
        db.session.commit()
        return jsonify({'message': 'Company deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Could not delete company'}), 500