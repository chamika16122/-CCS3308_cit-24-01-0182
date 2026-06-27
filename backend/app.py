from flask import Flask, jsonify, request
from flask_cors import CORS
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime

app = Flask(__name__)
CORS(app)

DB_HOST = os.getenv('DB_HOST', 'postgres_db')
DB_NAME = os.getenv('DB_NAME', 'todoapp')
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASSWORD = os.getenv('DB_PASSWORD', 'postgres')

def get_db_connection():
    max_retries = 5
    retry_count = 0
    while retry_count < max_retries:
        try:
            conn = psycopg2.connect(host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASSWORD)
            return conn
        except psycopg2.OperationalError:
            retry_count += 1
            if retry_count < max_retries:
                print(f"Database connection failed. Retrying ({retry_count}/{max_retries})...")
                import time
                time.sleep(2)
            else:
                raise

def init_db():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('''
            CREATE TABLE IF NOT EXISTS todos (
                id SERIAL PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                description TEXT,
                completed BOOLEAN DEFAULT FALSE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        cur.close()
        conn.close()
        print("✓ Database initialized successfully")
        return True
    except Exception as e:
        print(f"✗ Database initialization error: {e}")
        return False

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat(), 'service': 'todo-backend'}), 200

@app.route('/api/todos', methods=['GET'])
def get_todos():
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute('SELECT id, title, description, completed, created_at FROM todos ORDER BY created_at DESC')
        todos = cur.fetchall()
        todos_list = []
        for todo in todos:
            todo_dict = dict(todo)
            todo_dict['created_at'] = todo_dict['created_at'].isoformat()
            todos_list.append(todo_dict)
        cur.close()
        conn.close()
        print(f"✓ Retrieved {len(todos_list)} todos")
        return jsonify(todos_list), 200
    except Exception as e:
        print(f"✗ Error retrieving todos: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/todos', methods=['POST'])
def create_todo():
    try:
        data = request.json
        if not data or 'title' not in data:
            return jsonify({'error': 'Title is required'}), 400
        title = data.get('title').strip()
        description = data.get('description', '').strip()
        if not title:
            return jsonify({'error': 'Title cannot be empty'}), 400
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('INSERT INTO todos (title, description) VALUES (%s, %s) RETURNING id, title, description, completed, created_at', (title, description))
        todo = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        print(f"✓ Created todo: {title}")
        return jsonify({'id': todo[0], 'title': todo[1], 'description': todo[2], 'completed': todo[3], 'created_at': todo[4].isoformat(), 'message': 'Todo created successfully'}), 201
    except Exception as e:
        print(f"✗ Error creating todo: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute('SELECT id, title, description, completed, created_at FROM todos WHERE id = %s', (todo_id,))
        todo = cur.fetchone()
        cur.close()
        conn.close()
        if not todo:
            return jsonify({'error': 'Todo not found'}), 404
        todo_dict = dict(todo)
        todo_dict['created_at'] = todo_dict['created_at'].isoformat()
        return jsonify(todo_dict), 200
    except Exception as e:
        print(f"✗ Error retrieving todo: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    try:
        data = request.json
        if data is None or 'completed' not in data:
            return jsonify({'error': 'Completed status is required'}), 400
        completed = data.get('completed')
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT id FROM todos WHERE id = %s', (todo_id,))
        if not cur.fetchone():
            cur.close()
            conn.close()
            return jsonify({'error': 'Todo not found'}), 404
        cur.execute('UPDATE todos SET completed = %s WHERE id = %s', (completed, todo_id))
        conn.commit()
        cur.close()
        conn.close()
        status_text = "completed" if completed else "reopened"
        print(f"✓ Todo {todo_id} marked as {status_text}")
        return jsonify({'id': todo_id, 'completed': completed, 'message': 'Todo updated successfully'}), 200
    except Exception as e:
        print(f"✗ Error updating todo: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT id FROM todos WHERE id = %s', (todo_id,))
        if not cur.fetchone():
            cur.close()
            conn.close()
            return jsonify({'error': 'Todo not found'}), 404
        cur.execute('DELETE FROM todos WHERE id = %s', (todo_id,))
        conn.commit()
        cur.close()
        conn.close()
        print(f"✓ Todo {todo_id} deleted")
        return jsonify({'id': todo_id, 'message': 'Todo deleted successfully'}), 200
    except Exception as e:
        print(f"✗ Error deleting todo: {e}")
        return jsonify({'error': str(e)}), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    print("=" * 50)
    print("🚀 Todo Backend API Starting")
    print("=" * 50)
    print(f"Database: {DB_HOST}/{DB_NAME}")
    print(f"User: {DB_USER}")
    print()
    if not init_db():
        print("⚠️  Database initialization failed, attempting to continue...")
    print()
    print("Starting Flask development server...")
    print("📡 API running at http://0.0.0.0:5000")
    print()
    app.run(host='0.0.0.0', port=5000, debug=False)
