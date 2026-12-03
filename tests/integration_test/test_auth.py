
async def test_login_user(ac):
    token = await ac.post(
        "/auth/login",
        json={
            "email":"test@user.com",
            "password":"testuserpass"
        }
    )

    assert token