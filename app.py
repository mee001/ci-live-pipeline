from flask import Flask, render_template, request, redirect
import redis, os, time
app = Flask(__name__)
START_TIME = time.time()
try:
    r = redis.Redis(host=os.getenv('REDIS_HOST', 'redis-db'), port=6379, decode_responses=True)
    r.ping()
    USE_REDIS = True
except:
    USE_REDIS = False
    todos = []
@app.route('/')
def index():
    items = r.lrange('todos', 0, -1) if USE_REDIS else todos
    return render_template('index.html', todos=items, use_redis=USE_REDIS)
@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    if task:
        r.rpush('todos', task) if USE_REDIS else todos.append(task)
    return redirect('/')
@app.route('/delete/<int:id>')
def delete(id):
    if USE_REDIS:
        r.lrem('todos', 1, r.lindex('todos', id))
    elif 0 <= id < len(todos):
        todos.pop(id)
    return redirect('/')
@app.route('/health')
def health():
    return {"status": "healthy", "uptime": round(time.time() - START_TIME, 2)}, 200
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
