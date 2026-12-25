from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
  return """
   <h1>Student Study Planner</h1>
   <h2>Welcome, Student!</h2>
   <p>Plan your daily studies smartly .</p>
   """

if __name__ == '__main__' : app.run(debug=True)
