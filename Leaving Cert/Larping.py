from flask import Flask,render_template, url_for, request
import sqlite3
app = Flask(__name__)


@app.route('/')
def home_page():
    return render_template('Larp.html')

@app.route('/about')
def about_page():
    return render_template('about.html')
#Results

@app.route('/Survey')
def Survey_page():
    return render_template('Survey.html')

@app.route('/receive_form_data',methods=['POST'])
def receive_form_data():
    data = request.form
    print(request.form)
    #return 'Apple'
    conn = sqlite3.connect("form_data.db")
    name = data.get("name", "")
    email = data.get("email", "Not specified")
    age = data.get("age", "")
    recommend = data.get("recommend", "")
    experience = data.get("experience", "off")
    comments = data.get("comments", "")
    sqlite3.connect("form_data.db")
    cursor = conn.cursor()
    cursor.execute(
    """
    INSERT INTO submissions (Name, Email, Age, Recommend, Experience, Comments)         VALUES (?, ?, ?, ?, ?, ?)     """,
    (name, email, age, recommend, experience, comments))
    conn.commit()
    conn.close()
    return "Apple"
app.run()

if __name__ == "__main__":
    app.run()