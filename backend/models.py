from backend import db
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    
    # Relationships
    notes = db.relationship('Note', backref='author', lazy='dynamic')
    interviews = db.relationship('Interview', backref='candidate', lazy='dynamic')
    resumes = db.relationship('Resume', backref='user', lazy='dynamic')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'

class Company(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    description = db.Column(db.Text)
    website = db.Column(db.String(200))
    
    # Relationships
    jobs = db.relationship('Job', backref='company', lazy='dynamic')
    interviews = db.relationship('Interview', backref='company', lazy='dynamic')

    def __repr__(self):
        return f'<Company {self.name}>'

class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=False)
    company_id = db.Column(db.Integer, db.ForeignKey('company.id'), nullable=False)
    requirements = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    interviews = db.relationship('Interview', backref='job', lazy='dynamic')

    def __repr__(self):
        return f'<Job {self.title} at {self.company.name}>'

class Interview(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey('company.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('job.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    scheduled_at = db.Column(db.DateTime, nullable=False)
    round_number = db.Column(db.Integer, default=1)
    status = db.Column(db.String(20), default='scheduled')  # scheduled, completed, cancelled
    feedback = db.Column(db.Text)
    recording_url = db.Column(db.String(500))
    
    # Relationships
    notes = db.relationship('Note', backref='interview', lazy='dynamic')

    def __repr__(self):
        return f'<Interview {self.company.name} Round {self.round_number}>'

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_public = db.Column(db.Boolean, default=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    interview_id = db.Column(db.Integer, db.ForeignKey('interview.id'))
    type = db.Column(db.String(20))  # personal, interview, preparation
    tags = db.Column(db.String(200))  # Comma-separated tags

    def __repr__(self):
        return f'<Note {self.title}>'

class Resume(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    file_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    ai_feedback = db.Column(db.Text)  # Stores AI-generated feedback
    
    def __repr__(self):
        return f'<Resume {self.title}>'