from firebase_admin import auth

def register_user(email, password):
    try:
        user = auth.create_user(email=email, password=password)
        return {"uid": user.uid, "email": user.email}
    except Exception as e:
        print("Error creating user:", e)
        return None

def login_user(email, password):
    try:
        user = auth.get_user_by_email(email)
        return {"uid": user.uid, "email": user.email}
    except Exception as e:
        print("Error logging in user:", e)
        return None
