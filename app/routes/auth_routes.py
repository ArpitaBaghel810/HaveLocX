from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user
from app.extensions import db, bcrypt
from app.models import Student

bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('student.dashboard'))
    
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        student = Student.query.filter_by(email=email).first()
        
        if student and bcrypt.check_password_hash(student.password, password):
            login_user(student)
            flash(f'Welcome back, {student.name}!', 'success')
            return redirect(url_for('student.dashboard'))
        else:
            flash('Login failed. Check email and password.', 'danger')
    
    return render_template('auth/login.html')

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('student.dashboard'))
    
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        skills = request.form.get('skills', '')
        
        existing = Student.query.filter_by(email=email).first()
        if existing:
            flash('Email already registered. Please login.', 'danger')
            return redirect(url_for('auth.login'))
        
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        student = Student(name=name, email=email, password=hashed_password, skills=skills)
        
        db.session.add(student)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/register.html')

@bp.route('/logout')
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))
