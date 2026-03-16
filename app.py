from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample data for furniture
furniture_items = [
    {"id": 1, "name": "Sofa", "description": "A comfortable sofa", "price": 500},
    {"id": 2, "name": "Chair", "description": "A wooden chair", "price": 150},
    {"id": 3, "name": "Table", "description": "A dining table", "price": 300},
]

@app.route('/furniture', methods=['GET'])
def get_furniture():
    return jsonify(furniture_items)

@app.route('/furniture/<int:item_id>', methods=['GET'])
def get_furniture_item(item_id):
    item = next((item for item in furniture_items if item['id'] == item_id), None)
    if item:
        return jsonify(item)
    else:
        return jsonify({"error": "Item not found"}), 404

@app.route('/furniture', methods=['POST'])
def add_furniture():
    new_item = request.json
    furniture_items.append(new_item)
    return jsonify(new_item), 201

if __name__ == '__main__':
    app.run(debug=True)