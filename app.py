from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import date

app = Flask(__name__)

# Configure Database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///wishlist.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database Model
class WishlistItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    budget = db.Column(db.Float, nullable=False)
    spent = db.Column(db.Float, default=0.0)
    option_a = db.Column(db.String(100))
    option_b = db.Column(db.String(100))
    option_c = db.Column(db.String(100))
    status = db.Column(db.String(20), default='Pending')
    date_done = db.Column(db.String(20)) 

# --- ROUTES ---

@app.route('/')
def home():
    items = WishlistItem.query.all()
    
    # Calculate totals
    total_budget = sum(item.budget for item in items)
    total_spent = sum(item.spent for item in items if item.status == 'Purchased')
    
    return render_template('index.html', items=items, total_budget=total_budget, total_spent=total_spent)

@app.route('/add', methods=['POST'])
def add():
    name = request.form.get('name')
    budget = request.form.get('budget')
    
    new_item = WishlistItem(
        name=name,
        budget=float(budget) if budget else 0.0,
        option_a=request.form.get('option_a'),
        option_b=request.form.get('option_b'),
        option_c=request.form.get('option_c')
    )
    
    db.session.add(new_item)
    db.session.commit()
    return redirect(url_for('home'))

@app.route('/purchase/<int:id>', methods=['POST'])
def purchase(id):
    item = WishlistItem.query.get_or_404(id)
    spent_amount = request.form.get('spent')
    
    # Update item with the exact amount spent
    item.spent = float(spent_amount) if spent_amount else 0.0
    item.status = 'Purchased'
    item.date_done = date.today().strftime("%Y-%m-%d")
    
    db.session.commit()
    return redirect(url_for('home'))

@app.route('/delete/<int:id>')
def delete(id):
    item_to_delete = WishlistItem.query.get_or_404(id)
    db.session.delete(item_to_delete)
    db.session.commit()
    return redirect(url_for('home'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)