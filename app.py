from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your_todo_secret_key' # Change this to a strong, random key

# In-memory list to store tasks. In a real app, this would be a database.
# Each task is a dictionary with id, description, and completed status.
tasks = [
    {"id": 1, "description": "Learn Flask basics", "completed": False},
    {"id": 2, "description": "Build Portfolio Website", "completed": True},
    {"id": 3, "description": "Create Blog Platform", "completed": True},
    {"id": 4, "description": "Develop Event Registration Site", "completed": True},
    {"id": 5, "description": "Start To-Do List App", "completed": False},
]

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        task_description = request.form['description']
        if task_description:
            new_id = max([t['id'] for t in tasks]) + 1 if tasks else 1
            tasks.append({"id": new_id, "description": task_description, "completed": False})
            flash('Task added successfully!', 'success')
        else:
            flash('Task description cannot be empty!', 'danger')
        return redirect(url_for('index'))

    filter_completed = request.args.get('completed')
    
    if filter_completed == 'true':
        filtered_tasks = [t for t in tasks if t['completed']]
    elif filter_completed == 'false':
        filtered_tasks = [t for t in tasks if not t['completed']]
    else:
        filtered_tasks = tasks
        
    return render_template('index.html', tasks=filtered_tasks, current_filter=filter_completed)

@app.route('/toggle/<int:task_id>')
def toggle_completed(task_id):
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = not task['completed']
            flash('Task status updated!', 'info')
            break
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    global tasks
    initial_len = len(tasks)
    tasks = [task for task in tasks if task['id'] != task_id]
    if len(tasks) < initial_len:
        flash('Task deleted successfully!', 'warning')
    else:
        flash('Task not found!', 'danger')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5003)