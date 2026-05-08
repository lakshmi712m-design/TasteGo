from flask import Flask, render_template,request,url_for,redirect
from extensions import db
from models import User, Restaurant, Order, Menu, DeliveryPartner, ConnectionTest
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = \
    'mysql+mysqlconnector://TasteGo_user:TasteGo@localhost/tastego_db'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'TasteGo'

db.init_app(app)

with app.app_context():
    db.create_all()
    print("Tables created successfully")

@app.route('/')
def home():
    return render_template('home.html')



@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        user = User.query.filter_by(
            email=email,
            password=password
        ).first()

        if user:
            return redirect(url_for('home'))

        return "Invalid Email or Password"

    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        role=request.form['role']

        user = User(
            name=name,
            email=email,
            password=password,
            role=role
        )

        db.session.add(user)
        db.session.commit()

        return redirect(url_for('home'))

    return render_template('register.html')

if __name__ == '__main__':
    app.run(debug=True)