def test_register_student(client):
    student_data = {
        "student_name": "John Doe",
        "student_id": "S12345",
        "age": 20,
        "email": "johndoe@example.com",
        "password": "securepassword123"
    }
    response = client.post("/students/", json=student_data)
    assert response.status_code == 201
    data = response.json()
    assert data["student_name"] == "John Doe"
    assert data["student_id"] == "S12345"
    assert "id" in data
    assert "password" not in data

def test_register_duplicate_student(client):
    student_data = {
        "student_name": "John Doe",
        "student_id": "S12345",
        "age": 20,
        "email": "johndoe@example.com",
        "password": "securepassword123"
    }
    # First registration
    client.post("/students/", json=student_data)
    
    # Second registration with same student_id
    response = client.post("/students/", json=student_data)
    assert response.status_code == 400
    assert "already exists" in response.json()["detail"]

def test_login_and_auth_flow(client):
    # Register student
    student_data = {
        "student_name": "Jane Doe",
        "student_id": "S67890",
        "age": 21,
        "email": "janedoe@example.com",
        "password": "securepassword456"
    }
    client.post("/students/", json=student_data)

    # Attempt to access protected list before login
    protected_response = client.get("/students/")
    assert protected_response.status_code == 401

    # Login via /token endpoint
    login_response = client.post(
        "/token",
        data={"username": "janedoe@example.com", "password": "securepassword456"}
    )
    assert login_response.status_code == 200
    token_data = login_response.json()
    assert "access_token" in token_data
    token = token_data["access_token"]

    # Access protected endpoint with token
    headers = {"Authorization": f"Bearer {token}"}
    protected_response = client.get("/students/", headers=headers)
    assert protected_response.status_code == 200
    assert len(protected_response.json()) == 1

def test_update_and_delete_student(client):
    # Register student
    student_data = {
        "student_name": "Bob Smith",
        "student_id": "S55555",
        "age": 22,
        "email": "bobsmith@example.com",
        "password": "password123"
    }
    create_res = client.post("/students/", json=student_data)
    db_id = create_res.json()["id"]

    # Login to get token
    login_response = client.post(
        "/token",
        data={"username": "S55555", "password": "password123"}
    )
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Update student details
    update_data = {
        "student_name": "Robert Smith",
        "age": 23
    }
    update_res = client.put(f"/students/{db_id}", json=update_data, headers=headers)
    assert update_res.status_code == 200
    assert update_res.json()["student_name"] == "Robert Smith"
    assert update_res.json()["age"] == 23

    # Delete student
    delete_res = client.delete(f"/students/{db_id}", headers=headers)
    assert delete_res.status_code == 204

    # Confirm deletion
    get_res = client.get(f"/students/{db_id}", headers=headers)
    assert get_res.status_code == 404
