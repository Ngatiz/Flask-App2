from flask import Flask, render_template, request, url_for

app = Flask(__name__)

@app.route('/')
def home():
    username="Vick"
    welcome_message = F"Welcome to the Flask app, {username}!"
    return render_template('index.html', title='Home', name=username, welcomeMessage=welcome_message)

@app.route('/about')
def about():
    return "This is the about page."

@app.route('/contact')
def contact():
    return "This is the contact page."

@app.route('/services')
def services():
    return "These are our services."

@app.route('/portfolio')
def portfolio():
    return "This is our portfolio."

@app.route('/team')
def team():
    return "This is our team page."

@app.route('/products')
def products():
    products_list=[
        {'name': 'Smartwatch', 'price': 10.99, 'model': 'SW123'},
        {'name': 'Laptop', 'price': 12.99, 'model': 'T237'},
        {'name': 'Tablet', 'price': 9.99, 'model': 'P158'}
    ]
    return render_template('products.html', title='Products', products_list=products_list)

@app.route('/company')
def company():
    company_data = {
        "name": "Tech Innovations Ltd",
        "founded": 2010,
        "ceo": "Sarah Wilson",
        "departments": ["R&D", "Sales", "Support", "HR"],
        "locations": {"HQ": "New York", "Branch": "London"},
        "public": False
    }
    return render_template('company.html', title='Company', company=company_data)

if __name__ == '__main__':
    app.run(debug=True, port=7000)
