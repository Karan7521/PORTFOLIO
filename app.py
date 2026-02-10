from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

portfolio_data = {
    "name": "Karan Seth",
    "title": "Full Stack Developer",
    "projects": [
        {
            "name": "AI Career Navigator",
            "description": "An AI-powered platform that connects job seekers with skill training and job opportunities.",
            "tech": "Python, LLMs, Streamlit"
        },
        {
            "name": "Student Management System",
            "description": "Web app to manage student records, attendance, and performance.",
            "tech": "Flask, MySQL, HTML/CSS"
        }
    ],
    "skills": ["Python", "JavaScript", "HTML", "CSS", "Flask", "SQL"],
    "education": "B.Tech in Computer Science (Pursuing)",
    "experience": "Freelance Web Developer | Built multiple academic and business projects",
    "achievements": [
        "Participated in National Level Hackathon",
        "Developed AI-based Career Guidance System",
        "Designed Posters & Branding for College Events"
    ]
}

@app.route('/')
def home():
    return render_template("index.html", data=portfolio_data)

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')

    print(f"New message from {name} ({email}): {message}")
    return jsonify({"status": "Message received successfully!"})

if __name__ == '__main__':
    app.run(debug=True)
