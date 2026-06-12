from firebase_config import db
from datetime import datetime

def get_transactions(user_id):
    transactions_ref = db.collection("users").document(user_id).collection("transactions")
    docs = transactions_ref.stream()
    data = []
    for doc in docs:
        t = doc.to_dict()
        t['id'] = doc.id
        if 'date' not in t:
            t['date'] = datetime.now()
        data.append(t)
    return data

def add_transaction(user_id, data):
    transactions_ref = db.collection("users").document(user_id).collection("transactions")
    if "date" not in data:
        data["date"] = datetime.now()
    transactions_ref.add(data)

def delete_transaction(user_id, trans_id):
    ref = db.collection("users").document(user_id).collection("transactions").document(trans_id)
    ref.delete()
