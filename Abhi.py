from flask import Flask
app = Flask(__name__)
@app.route("/")
def home():
   return "Hello Abhijeet — Flask website is running successfully!"
if __name__ == "__main__":
   # 0.0.0.0 means koi bhi device same network se access kar sakta hai
   app.run(host="0.0.0.0", port=8000)