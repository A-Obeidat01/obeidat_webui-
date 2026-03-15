from fastapi import APIRouter, Depends
import json
from pathlib import Path
from open_webui.models.users import Users
from open_webui.utils.auth import get_admin_user

router = APIRouter()

LICENSE_PATH = Path(__file__).resolve().parents[1] / "license" / "license.json"


@router.get("/license-status")
def get_license_status(user=Depends(get_admin_user)):
    with open(LICENSE_PATH, "r", encoding="utf-8") as f:
        license_data = json.load(f)

    max_users = license_data.get("max_users", 0)
    current_users = Users.get_num_users()

    status = "active"
    if current_users >= max_users:
        status = "limit_reached"

    return {
        "license_name": license_data.get("license_name"),
        "max_users": max_users,
        "current_users": current_users,
        "status": status
    }