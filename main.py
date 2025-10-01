from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# Veritabanı yapılandırması
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Veritabanı modeli (tablo yapısı)
class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), nullable=False)
    text = db.Column(db.Text, nullable=False)
    date_submitted = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"Feedback('{self.email}', '{self.date_submitted}')"

# Ana sayfa rotası
@app.route('/')
def index():
    all_feedback = Feedback.query.order_by(Feedback.date_submitted.desc()).all()
    return render_template('index.html', all_feedback=all_feedback)

# Beceriler bölümü için POST rotası
@app.route('/skills', methods=['GET', 'POST'])
def process_skills():
    active_project = None
    if request.method == 'POST':
        if request.form.get('button_python'):
            active_project = 'python'
        elif request.form.get('button_discord'):
            active_project = 'discord'
        elif request.form.get('button_html'):
            active_project = 'html'
        elif request.form.get('button_db'):
            active_project = 'db'
    
    all_feedback = Feedback.query.order_by(Feedback.date_submitted.desc()).all()
    return render_template('index.html', active_project=active_project, all_feedback=all_feedback)

# Geri bildirim formu için POST rotası
@app.route('/feedback', methods=['POST'])
def save_feedback():
    email = request.form.get('email')
    text = request.form.get('text')

    if email and text:
        new_feedback = Feedback(email=email, text=text)
        db.session.add(new_feedback)
        db.session.commit()
    
    return redirect(url_for('index'))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)