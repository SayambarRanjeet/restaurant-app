from flask import Flask, render_template, request
import pymysql

app = Flask(__name__)

db = pymysql.connect(
host="terraform-20260310163534008400000002.cv2so0g2e90t.ap-south-1.rds.amazonaws.com",
user="admin",
password="Pass2026",
database="restaurant"
)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/order', methods=['POST'])
def order():

    name = request.form['name']
    food = request.form['food']

    cursor = db.cursor()

    cursor.execute(
    "INSERT INTO orders(name,food) VALUES(%s,%s)",
    (name,food)
    )

    db.commit()

    return "Order placed successfully!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
