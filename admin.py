from config import OWNER_IDS

ADMINS = set()

def is_owner(user_id):
    return str(user_id) in OWNER_IDS

def is_admin(user_id):
    return is_owner(user_id) or str(user_id) in ADMINS

def add_admin(requester_id, target_id):
    requester_id = str(requester_id)
    target_id = str(target_id)

    if not is_owner(requester_id):
        return "⛔ শুধু Bot Owner Admin যোগ করতে পারবে!"

    if target_id in OWNER_IDS:
        return "👑 এই ID আগে থেকেই Owner!"

    ADMINS.add(target_id)
    return "✅ নতুন Admin যোগ হয়েছে!"

def remove_admin(requester_id, target_id):
    requester_id = str(requester_id)
    target_id = str(target_id)

    if not is_owner(requester_id):
        return "⛔ শুধু Bot Owner Admin বাদ দিতে পারবে!"

    if target_id not in ADMINS:
        return "❌ এই ID Admin নয়!"

    ADMINS.remove(target_id)
    return "✅ Admin বাদ দেওয়া হয়েছে!"

def list_admins(requester_id):
    if not is_owner(str(requester_id)):
        return "⛔ শুধু Owner Admin List দেখতে পারবে!"

    if not ADMINS:
        return "এখনো কোনো Admin নেই।"

    return "👑 Admin List:\n" + "\n".join(ADMINS)
