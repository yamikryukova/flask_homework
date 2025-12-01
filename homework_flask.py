from flask import Flask, request, jsonify, abort
from datetime import datetime

app = Flask(__name__)

ads = {}
next_id = 1


@app.route('/ads', methods=['POST'])
def create_ad():
    global next_id
    data = request.get_json()

    if not data or 'title' not in data or 'description' not in data or 'owner' not in data:
        return jsonify({"error": "Отсуствуют обязательные поля"}), 400

    ad = {
        'id': next_id,
        'title': data['title'],
        'description': data['description'],
        'created_at': datetime.utcnow().isoformat(),
        'owner': data['owner']
    }
    ads[next_id] = ad
    next_id += 1

    return jsonify(ad), 201


@app.route('/ads/<int:ad_id>', methods=['GET'])
def get_ad(ad_id):
    ad = ads.get(ad_id)
    if not ad:
        return jsonify({"error": "Объявление не найдено"}), 404
    return jsonify(ad)


@app.route('/ads/<int:ad_id>', methods=['DELETE'])
def delete_ad(ad_id):
    if ad_id in ads:
        del ads[ad_id]
        return jsonify({"message": "Объявление удалено"}), 200
    else:
        return jsonify({"error": "Объявление не найдено"}), 404


@app.route('/ads/<int:ad_id>', methods=['PUT'])
def update_ad(ad_id):
    ad = ads.get(ad_id)
    if not ad:
        return jsonify({"error": "Объявление не найдено"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "Не предоставлены данные"}), 400

    for field in ['title', 'description', 'owner']:
        if field in data:
            ad[field] = data[field]

    return jsonify(ad), 200


if __name__ == '__main__':
    app.run(debug=True)
