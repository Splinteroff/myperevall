from flask import Flask, request, jsonify
from flask_swagger_ui import get_swaggerui_blueprint
from database import DatabaseManager
import os

app = Flask(__name__)

# Swagger configuration
SWAGGER_URL = '/api/docs'
API_URL = '/static/swagger.json'
swaggerui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={'app_name': "MyPer API"}
)
app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)

db = DatabaseManager()

@app.route('/api/items', methods=['GET'])
def get_items():
    """
    Get all items
    ---
    responses:
      200:
        description: List of all items
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
              name:
                type: string
              description:
                type: string
              created_at:
                type: string
                format: date-time
    """
    try:
        items = db.execute_query("SELECT * FROM items")
        return jsonify(items), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    """
    Get item by ID
    ---
    parameters:
      - name: item_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Item found
      404:
        description: Item not found
    """
    try:
        item = db.execute_query("SELECT * FROM items WHERE id = %s", (item_id,))
        if item:
            return jsonify(item[0]), 200
        return jsonify({"error": "Item not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/items', methods=['POST'])
def create_item():
    """
    Create new item
    ---
    parameters:
      - in: body
        name: body
        schema:
          type: object
          required:
            - name
          properties:
            name:
              type: string
            description:
              type: string
    responses:
      201:
        description: Item created
    """
    try:
        data = request.get_json()
        result = db.execute_query(
            "INSERT INTO items (name, description) VALUES (%s, %s) RETURNING id",
            (data['name'], data.get('description')))
        return jsonify({"id": result[0]['id']}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    with DatabaseManager() as db:
        db.create_tables()
    app.run(host='0.0.0.0', port=5000)