from flask import Blueprint, render_template
from app.models import Company

bp = Blueprint('company', __name__, url_prefix='/companies')

@bp.route('/')
def list_companies():
    companies = Company.query.all()
    return render_template('company/list.html', companies=companies)