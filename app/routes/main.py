from flask import Blueprint, request, jsonify
from ..helpers.search import SearchParser, apply_sorting
from ..models.card import Card

main_bp = Blueprint('main', __name__)

@main_bp.route('/cards', methods=['GET'])
def search():
    query_string = request.args.get('query')
    print(query_string)
    page = request.args.get('page', 1, type=int)
    sort_by = request.args.get('sort_by', 'name')
    sort_dir = request.args.get('sort_dir', 'asc')

    allowed_per_page = [30, 60, 100]
    per_page = request.args.get('per_page', None, type=int)
    if per_page not in allowed_per_page:
        per_page = 30

    parser = SearchParser()
    query = parser.parse(query_string)

    # Apply sorting
    query = apply_sorting(query, sort_by, sort_dir)

    # Get paginated results
    results = query.paginate(page=page, per_page=per_page, error_out=False)

    return jsonify({
        'cards': [card.to_dict() for card in results.items],
        'total': results.total,
        'pages': results.pages,
        'page': results.page,
        'sort_by': sort_by,
        'sort_dir': sort_dir
    })
