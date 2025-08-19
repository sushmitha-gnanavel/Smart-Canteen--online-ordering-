from flask import Flask,render_template,request,redirect,url_for, session
import sqlite3
from functools import wraps
app=Flask(__name__,static_folder='static')
app.secret_key ="sushmitha"

# Creating a database
def OrderDb():
    connection=sqlite3.connect("orders.db")
    c=connection.cursor()
    c.execute("""
            CREATE TABLE IF NOT EXISTS Orders(
              id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT NOT NULL,role TEXT ,year TEXT,dept TEXT, tel TEXT NOT NULL,time TEXT,items TEXT,
              total_cost REAL )

   """ )
    connection.commit()
    connection.close()
OrderDb()

#including the html file

@app.route('/')
def index():
    return render_template('front.html')

#home page
@app.route('/home')
def home():
    return render_template('index.html')
 

#submission
@app.route('/submit',methods=['GET','POST'])
def submit():
  if request.method == 'POST':
   name=request.form['name']
   role=request.form.get('role','')
   year=request.form.get('year','')
   dept=request.form.get('dept','')
   tel=request.form['tel']
   time=request.form['time']
   items = request.form['items'] 
   total_cost = request.form['totalCost']

   connection=sqlite3.connect("orders.db")
   c=connection.cursor()
   c.execute("""
           INSERT INTO Orders(name,role,year,dept,tel,time,items,total_cost) VALUES(?,?,?,?,?,?,?,?) """,
                   (name,role,year,dept,tel,time,items,total_cost)  
                   )
   connection.commit()
   connection.close()
   return "Your Order placed Sucessfully"  
  return redirect(url_for('home'))

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for('admin'))
        return f(*args, **kwargs)
    return decorated_function

#To view the order by the admin
@app.route('/view_orders')
@login_required
def view():

  connection=sqlite3.connect("orders.db")
  c=connection.cursor()
  c.execute("SELECT * FROM Orders")
  orders=c.fetchall()
  connection.close()
  return render_template('view.html',orders=orders)

# For Admin login access
@app.route('/admin', methods=['GET','POST'])
def admin():
    if request.method == 'POST':
      
        password = request.form['password']
        if password == 'admin123':  
            session["user_id"] =1
            return redirect(url_for('view'))
        else:
            return " Invalid passcode"
    return render_template('orders.html')

@app.route('/delete', methods=['POST'])
def delete_order():
    conn = sqlite3.connect("orders.db")
    c = conn.cursor()
    c.execute("DELETE FROM Orders")
   # c.execute("DELETE FROM Orders WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return ("Orders Deleted")



@app.route('/logout')
def logout():
    session.pop("user_id",None)
    return redirect(url_for("admin"))

if __name__ == '__main__':
    app.run(debug=True)
