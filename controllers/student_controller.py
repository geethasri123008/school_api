from flask import Blueprint, request, jsonify
from database import conn, cursor

student_bp = Blueprint("student_bp", __name__)

# CREATE STUDENT
@student_bp.route("/students", methods=["POST"])
def add_student():

    data = request.json

    sql = """
    INSERT INTO students(name, age, class_name)
    VALUES (%s, %s, %s)
    """

    values = (
        data["name"],
        data["age"],
        data["class_name"]
    )

    cursor.execute(sql, values)
    conn.commit()

    return jsonify({
        "message": "Student Added"
    })


# GET ALL STUDENTS
@student_bp.route("/students", methods=["GET"])
def get_students():

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    return jsonify(students)


# GET SINGLE STUDENT
@student_bp.route("/students/<int:id>", methods=["GET"])
def get_student(id):

    sql = "SELECT * FROM students WHERE student_id = %s"

    cursor.execute(sql, (id,))

    student = cursor.fetchone()

    return jsonify(student)


# UPDATE STUDENT
@student_bp.route("/students/<int:id>", methods=["PUT"])
def update_student(id):

    data = request.json

    sql = """
    UPDATE students
    SET name=%s, age=%s, class_name=%s
    WHERE student_id=%s
    """

    values = (
        data["name"],
        data["age"],
        data["class_name"],
        id
    )

    cursor.execute(sql, values)
    conn.commit()

    return jsonify({
        "message": "Student Updated"
    })


# DELETE STUDENT
@student_bp.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):

    sql = "DELETE FROM students WHERE student_id=%s"

    cursor.execute(sql, (id,))
    conn.commit()

    return jsonify({
        "message": "Student Deleted"
    })