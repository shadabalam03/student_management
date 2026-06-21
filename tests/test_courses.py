def test_course_crud_flow(client):
    # Register and login to get auth token
    student_data = {
        "student_name": "Test User",
        "student_id": "STEST",
        "age": 20,
        "email": "test@example.com",
        "password": "password"
    }
    client.post("/students/", json=student_data)
    login_response = client.post("/token", data={"username": "STEST", "password": "password"})
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create Course
    course_data = {
        "course_code": "CS101",
        "course_name": "Introduction to Computer Science",
        "description": "Learn the basics of programming",
        "credits": 4
    }
    create_res = client.post("/courses/", json=course_data, headers=headers)
    assert create_res.status_code == 201
    course = create_res.json()
    assert course["course_code"] == "CS101"
    assert course["credits"] == 4
    course_id = course["id"]

    # Duplicate course code check
    dup_res = client.post("/courses/", json=course_data, headers=headers)
    assert dup_res.status_code == 400

    # Get Course by ID
    get_res = client.get(f"/courses/{course_id}", headers=headers)
    assert get_res.status_code == 200
    assert get_res.json()["course_name"] == "Introduction to Computer Science"

    # List Courses
    list_res = client.get("/courses/", headers=headers)
    assert list_res.status_code == 200
    assert len(list_res.json()) == 1

    # Update Course
    update_data = {
        "course_name": "Intro to CS",
        "credits": 3
    }
    update_res = client.put(f"/courses/{course_id}", json=update_data, headers=headers)
    assert update_res.status_code == 200
    assert update_res.json()["course_name"] == "Intro to CS"
    assert update_res.json()["credits"] == 3

    # Delete Course
    delete_res = client.delete(f"/courses/{course_id}", headers=headers)
    assert delete_res.status_code == 204

    # Get deleted course
    get_del_res = client.get(f"/courses/{course_id}", headers=headers)
    assert get_del_res.status_code == 404
