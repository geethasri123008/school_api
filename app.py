from flask import Flask
from controllers.student_controller import student_bp  # 👈 THIS is the correct import

app = Flask(__name__)

# REGISTER BLUEPRINT
app.register_blueprint(student_bp)

@app.route("/")
def home():
    return "Flask is Working!"

if __name__ == "__main__":
    app.run(debug=True)