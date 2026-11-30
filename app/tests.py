def make_user(app, role, name):
    client = app.test_client()

    response = client.post(
        "/api/auth/register",
        json={
            "email": f"{name.lower().replace(' ', '.')}@example.com",
            "password": "StrongPass123!",
            "name": name,
        },
    )

    assert response.status_code == 201

    user = response.get_json()

    if user.get("role") != role:
        user_id = user["id"]
        store = app.extensions["store"]
        store.update_user(user_id, {"role": role})

    return user


def signed_in(app, user):
    client = app.test_client()

    response = client.post(
        "/api/auth/login",
        json={
            "email": user["email"],
            "password": "StrongPass123!",
        },
    )

    assert response.status_code == 200

    token = response.get_json()["access_token"]

    client.environ_base["HTTP_AUTHORIZATION"] = f"Bearer {token}"

    return client