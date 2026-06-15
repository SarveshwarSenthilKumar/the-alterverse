from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///alterverse.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Database Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    current_reality_id = db.Column(db.Integer, db.ForeignKey('reality.id'), nullable=True)
    posts = db.relationship('Post', backref='author', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Reality(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    color = db.Column(db.String(7), default='#3498db')
    users = db.relationship('User', backref='current_reality', foreign_keys='User.current_reality_id')
    posts = db.relationship('Post', backref='reality', lazy=True)
    
    @staticmethod
    def create_default_realities():
        if not Reality.query.first():
            realities = [
                Reality(name='Prime Reality', description='The baseline reality we all know', color='#3498db'),
                Reality(name='Cyberpunk 2077', description='High-tech, low-life future', color='#00ff00'),
                Reality(name='Medieval Fantasy', description='A world of magic and knights', color='#8b4513'),
                Reality(name='Post-Apocalyptic', description='Survival after the fall', color='#ff6b6b'),
                Reality(name='Steampunk', description='Victorian era with advanced technology', color='#cd7f32')
            ]
            db.session.add_all(realities)
            db.session.commit()

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    reality_id = db.Column(db.Integer, db.ForeignKey('reality.id'), nullable=False)
    likes = db.Column(db.Integer, default=0)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('feed'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists')
            return redirect(url_for('register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already exists')
            return redirect(url_for('register'))
        
        user = User(username=username, email=email)
        user.set_password(password)
        
        # Set default reality
        prime_reality = Reality.query.filter_by(name='Prime Reality').first()
        if prime_reality:
            user.current_reality_id = prime_reality.id
        
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful!')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('feed'))
        else:
            flash('Invalid username or password')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/feed')
@login_required
def feed():
    current_reality = current_user.current_reality
    posts = Post.query.filter_by(reality_id=current_reality.id).order_by(Post.timestamp.desc()).all()
    realities = Reality.query.all()
    return render_template('feed.html', posts=posts, current_reality=current_reality, realities=realities)

@app.route('/create_post', methods=['POST'])
@login_required
def create_post():
    content = request.form.get('content')
    reality_id = request.form.get('reality_id', current_user.current_reality_id)
    
    if content:
        post = Post(content=content, user_id=current_user.id, reality_id=reality_id)
        db.session.add(post)
        db.session.commit()
    
    return redirect(url_for('feed'))

@app.route('/switch_reality/<int:reality_id>')
@login_required
def switch_reality(reality_id):
    reality = Reality.query.get_or_404(reality_id)
    current_user.current_reality_id = reality.id
    db.session.commit()
    return redirect(url_for('feed'))

@app.route('/like_post/<int:post_id>')
@login_required
def like_post(post_id):
    post = Post.query.get_or_404(post_id)
    post.likes += 1
    db.session.commit()
    return redirect(url_for('feed'))

@app.route('/api/posts')
@login_required
def api_posts():
    reality_id = request.args.get('reality_id', current_user.current_reality_id)
    posts = Post.query.filter_by(reality_id=reality_id).order_by(Post.timestamp.desc()).all()
    return jsonify([{
        'id': post.id,
        'content': post.content,
        'author': post.author.username,
        'timestamp': post.timestamp.isoformat(),
        'reality': post.reality.name,
        'likes': post.likes
    } for post in posts])

@app.route('/api/realities')
@login_required
def api_realities():
    realities = Reality.query.all()
    return jsonify([{
        'id': reality.id,
        'name': reality.name,
        'description': reality.description,
        'color': reality.color
    } for reality in realities])

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        Reality.create_default_realities()
    app.run(debug=True, port=5000)
