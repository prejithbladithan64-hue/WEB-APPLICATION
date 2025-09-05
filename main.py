from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/course')
def course():
    return render_template('course.html')

@app.route('/department/<name>')
def department(name):
    departments = {
        "cse": {
            "title": "Computer Science and Engineering (CSE)",
            "image": "cse.jpg",
            "description": "AI, ML, Cybersecurity, Web Development, and more.",
            "hod": "Dr. k7 raja",
            "programs": ["B.Tech", "M.Tech", "Ph.D."],
            "labs": ["AI Lab", "Coding Lab", "Cloud Computing Lab"]
        },
        "ece": {
            "title": "Electronics and Communication Engineering (ECE)",
            "image": "ece.jpg",
            "description": "VLSI, Signal Processing, IoT, Embedded Systems.",
            "hod": "Dr.V.ABISHEK",
            "programs": ["B.Tech", "M.Tech"],
            "labs": ["VLSI Lab", "Communication Lab", "DSP Lab"]
        },
        "mech": {
            "title": "Mechanical Engineering (MECH)",
            "image": "mech.jpg",
            "description": "Thermal, Robotics, CAD/CAM, Manufacturing.",
            "hod": "Dr.s.surya",
            "programs": ["B.Tech", "M.Tech"],
            "labs": ["Robotics Lab", "Thermal Lab", "Fluid Mechanics Lab"]
        },
        "civil": {
            "title": "Civil Engineering",
            "image": "civil.jpg",
            "description": "Structures, Environmental Engineering, Construction.",
            "hod": "Dr.n.abishwa",
            "programs": ["B.Tech", "M.Tech"],
            "labs": ["Survey Lab", "Structural Lab", "Environmental Lab"]
        },
        "aids": {
            "title": "AI & Data Science (AIDS)",
            "image": "aids.jpg",
            "description": "ML, Deep Learning, Data Science & Engineering.",
            "hod": "Dr.M.ASHOKKUMAR",
            "programs": ["B.Tech"],
            "labs": ["AI Lab", "Data Analytics Lab"]
        },
        "eee": {
            "title": "Electrical and Electronics Engineering (EEE)",
            "image": "eee.jpg",
            "description": "Power Systems, Control Systems, Renewable Energy.",
            "hod": "Dr.D.JONES",
            "programs": ["B.Tech", "M.Tech"],
            "labs": ["Power Lab", "Machines Lab", "Control Lab"]
        }
    }

    dept = departments.get(name.lower())
    if not dept:
        return "<h1>Department not found</h1>", 404

    return render_template("department.html", department=dept)

if __name__ == '__main__':
    app.run(port=5000,debug=True)
