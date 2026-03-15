import json
from pathlib import Path

from open_webui.models.users import Users


LICENSE_FILE_PATH = Path(__file__).resolve().parent / "license.json"


class LicenseService:
    @staticmethod
    def load_license():
        if not LICENSE_FILE_PATH.exists():
            return {
                "enabled": False,
                "max_users": 0,
                "license_name": "Missing License",
            }

        with open(LICENSE_FILE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
        
    # Check if the license system is working or not.
    @staticmethod
    def is_enabled():
        license_data = LicenseService.load_license()
        return license_data.get("enabled", False)

    # Retrieves the maximum limit for the user
    @staticmethod
    def get_max_users():
        license_data = LicenseService.load_license()
        return int(license_data.get("max_users", 0))

    # Gets the current number of users from the database
    @staticmethod
    def get_current_user_count():
        return Users.get_num_users()

    # Checks whether the limit has been reached
    @staticmethod
    def is_user_limit_reached():
        if not LicenseService.is_enabled():
            return False

        current_users = LicenseService.get_current_user_count()
        max_users = LicenseService.get_max_users()

        return current_users >= max_users