from datetime import datetime, timedelta
import json


class LicenseChecker:
    def __init__(self, license_file="license.json"):
        self.license_file = license_file
        self.license_data = self._load_license()

    def _load_license(self):
        try:
            with open(self.license_file) as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {
                "trial_start": datetime.now().isoformat(),
                "activated": False
            }

    def is_valid(self) -> bool:
        if self.license_data.get("activated", False):
            return True

        trial_end = datetime.fromisoformat(self.license_data["trial_start"]) + timedelta(days=1)
        return datetime.now() < trial_end