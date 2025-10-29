from flask import Blueprint, request, jsonify
from app.models.web_visitors_model import WebVisitorModel

bp_web_visitors = Blueprint('web_visitors', __name__)

@bp_web_visitors.route('/web_visitors', methods=['GET', 'POST'])
def handle_visitors():
    if request.method == 'POST':
        data = request.get_json()
        ip = data.get('ip')
        location = data.get('location')
        user_agent = data.get('user_agent')

        if not ip or not user_agent:
            return jsonify({'message': 'IP dan User-Agent wajib diisi'}), 400

        WebVisitorModel.insert(ip, location, user_agent)
        return jsonify({'message': 'Visitor tracked successfully'}), 201

    elif request.method == 'GET':
        try:
            visitors = WebVisitorModel.get_all()
            return jsonify(visitors)
        except Exception as e:
            return jsonify({'error': str(e)}), 500
