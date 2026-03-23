from flask import Flask, render_template, request, redirect
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["groceryDB"]
collection = db["products"]

# HOME PAGE
@app.route('/')
def home():
    return render_template("index.html")

# ADD PRODUCT
@app.route('/add', methods=['GET', 'POST'])
def add_product():
    if request.method == 'POST':
        product = {
            "name": request.form['name'],
            "price": float(request.form['price']),
            "quantity": int(request.form['quantity'])
        }
        collection.insert_one(product)
        return redirect('/view')
    return render_template("add_product.html")

# VIEW PRODUCTS
@app.route('/view')
def view_products():
    products = list(collection.find())
    return render_template("view_products.html", products=products)

# DELETE PRODUCT
@app.route('/delete/<id>')
def delete_product(id):
    from bson.objectid import ObjectId
    collection.delete_one({"_id": ObjectId(id)})
    return redirect('/view')

# UPDATE PRODUCT
@app.route('/update/<id>', methods=['GET', 'POST'])
def update_product(id):
    from bson.objectid import ObjectId
    product = collection.find_one({"_id": ObjectId(id)})

    if request.method == 'POST':
        collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": {
                "name": request.form['name'],
                "price": float(request.form['price']),
                "quantity": int(request.form['quantity'])
            }}
        )
        return redirect('/view')

    return render_template("update_product.html", product=product)

if __name__ == "__main__":
    app.run(debug=True)
