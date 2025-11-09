from src.app import signup_for_activity, activities
from fastapi import HTTPException

email = "test@example.com"
activity = "Chess Club"

print("Before:", activities[activity]["participants"])
print("First call output:", signup_for_activity(activity, email))
print("Participants after first:", activities[activity]["participants"])

try:
    signup_for_activity(activity, email)
except HTTPException as e:
    print("Second call raised:", e.status_code, e.detail)
else:
    print("Second call did not raise — duplicate allowed (BUG)")
