from flask import Flask, render_template
app = Flask(__name__)   
@app.route("/")
def index():
    return render_template('index.html')
@app.route("/about")
def about():
    return render_template('items.html')
@app.route("/lost")
def lost():
    return render_template('report.html')
@app.route("/found")
def found():
    return render_template('lost.html')
@app.route("/contact")
def contact():
    return render_template('contact.html')
if __name__ == "__main__":
    app.run(debug=True) 
       