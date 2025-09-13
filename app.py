from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Todo(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(500), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f'{self.sno} - {self.title}'

@app.route("/", methods=['GET', 'POST'])
def hello_world():
    if request.method == 'POST':
        sno = request.form.get('sno')
        title = request.form['title']
        desc = request.form['desc']

        if sno:  # Update existing todo
            todo = Todo.query.filter_by(sno=int(sno)).first()
            if todo:
                todo.title = title
                todo.desc = desc
                db.session.commit()
        else:  # Add new todo
            todo = Todo(title=title, desc=desc)
            db.session.add(todo)
            db.session.commit()
        return redirect('/')

    # Check if updating
    update_sno = request.args.get('update')
    todo_to_update = None
    if update_sno:
        todo_to_update = Todo.query.filter_by(sno=int(update_sno)).first()

    allTodo = Todo.query.all()
    return render_template('index.html', allTodo=allTodo, todo_to_update=todo_to_update)

@app.route("/delete/<int:sno>")
def delete(sno):
    todo = Todo.query.filter_by(sno=sno).first()
    if todo:
        db.session.delete(todo)
        db.session.commit()
    return redirect('/')

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=8000)
