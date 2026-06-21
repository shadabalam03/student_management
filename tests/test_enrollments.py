def test_enrollment_workflow(client):
    # 1. Create a student
    student_res = client.post("/students/", json={
        "student_name": "Alice Green",
        "student_id": "ALICE01",
        "age": 19,
        "email": "alice@example.com",
        "password": "password"
    })
    student = student_res.json()
    student_pk = student["id"]

    # 2. Login to get token
    login_response = client.post("/token", data={"username": "ALICE01", "password": "password"})
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 3. Create a course
    course_res = client.post("/courses/", json={
        "course_code": "BIO101",
        "course_name": "Intro Biology",
        "description": "Introduction to cells",
        "credits": 3
    }, headers=headers)
    course = course_res.json()
    course_pk = course["id"]

    # 4. Enroll the student in the course
    enrollment_data = {
        "student_id": student_pk,
        "course_id": course_pk
    }
    enroll_res = client.post("/enrollments/", json=enrollment_data, headers=headers)
    assert enroll_res.status_code == 201
    enrollment = enroll_res.json()
    assert enrollment["student_id"] == student_pk
    assert enrollment["course_id"] == course_pk
    assert enrollment["grade"] is None
    enrollment_pk = enrollment["id"]

    # 5. Prevent duplicate enrollment
    dup_res = client.post("/enrollments/", json=enrollment_data, headers=headers)
    assert dup_res.status_code == 400

    # 6. List all enrollments (should return detailed info)
    list_res = client.get("/enrollments/", headers=headers)
    assert list_res.status_code == 200
    enrollments_list = list_res.json()
    assert len(enrollments_list) == 1
    assert enrollments_list[0]["student"]["student_name"] == "Alice Green"
    assert enrollments_list[0]["course"]["course_code"] == "BIO101"

    # 7. Update Grade
    grade_res = client.put(f"/enrollments/{enrollment_pk}", json={"grade": "A"}, headers=headers)
    assert grade_res.status_code == 200
    assert grade_res.json()["grade"] == "A"

    # 8. Filter by student/course
    student_filter_res = client.get(f"/enrollments/student/{student_pk}", headers=headers)
    assert student_filter_res.status_code == 200
    assert len(student_filter_res.json()) == 1

    course_filter_res = client.get(f"/enrollments/course/{course_pk}", headers=headers)
    assert course_filter_res.status_code == 200
    assert len(course_filter_res.json()) == 1

    # 9. Drop course
    drop_res = client.delete(f"/enrollments/{enrollment_pk}", headers=headers)
    assert drop_res.status_code == 204

    # 10. Confirm dropped course
    get_res = client.get(f"/enrollments/{enrollment_pk}", headers=headers)
    assert get_res.status_code == 404

def test_cascading_deletion(client):
    # Setup student
    student_res = client.post("/students/", json={
        "student_name": "Temp User",
        "student_id": "TEMP01",
        "age": 20,
        "email": "temp@example.com",
        "password": "password"
    })
    student_pk = student_res.json()["id"]

    # Login
    login_response = client.post("/token", data={"username": "TEMP01", "password": "password"})
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Setup course
    course_res = client.post("/courses/", json={
        "course_code": "PHY101",
        "course_name": "Physics",
        "credits": 3
    }, headers=headers)
    course_pk = course_res.json()["id"]

    # Enroll
    enroll_res = client.post("/enrollments/", json={
        "student_id": student_pk,
        "course_id": course_pk
    }, headers=headers)
    assert enroll_res.status_code == 201
    enroll_pk = enroll_res.json()["id"]

    # Delete Student and check if enrollment is deleted (cascade)
    del_student_res = client.delete(f"/students/{student_pk}", headers=headers)
    assert del_student_res.status_code == 204

    # Confirm enrollment is gone
    # Note: we need to use a valid token, but our student is deleted. 
    # However, since get_current_student_id only validates the student_id string from token signature 
    # (and doesn't require a DB lookup of the student itself unless specified, wait, let's see. 
    # Our get_current_student_id function:
    # "def get_current_student_id(token: str = Depends(oauth2_scheme)) -> str:
    #      ... return student_id"
    # It parses the JWT and returns the student_id. It doesn't query the DB, which is great!)
    # So the headers will still be authenticated.
    get_enroll_res = client.get(f"/enrollments/{enroll_pk}", headers=headers)
    assert get_enroll_res.status_code == 404
