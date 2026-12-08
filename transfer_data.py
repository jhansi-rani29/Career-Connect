import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "job_intern_protal.settings")

import django
django.setup()
from pathlib import Path

from django.conf import settings
from django.core.management import call_command
from django.db import connections

# Source: backed-up SQLite database
source_db = settings.BASE_DIR / "career_connect_backup.sqlite3"

if not source_db.exists():
    raise FileNotFoundError(f"Backup database not found: {source_db}")

# Register SQLite as a second database
source_config = connections.databases["default"].copy()
source_config["ENGINE"] = "django.db.backends.sqlite3"
source_config["NAME"] = str(source_db)

connections.databases["source"] = source_config
# Create a data fixture from SQLite
fixture = settings.BASE_DIR / "career_connect_transfer.json"

print("Exporting data from SQLite...")

call_command(
    "dumpdata",
    "accounts",
    "auth.group",
    database="source",
    exclude=["contenttypes", "auth.permission"],
    indent=2,
    output=str(fixture),
)

print("SQLite data exported successfully.")
print("Importing data into PostgreSQL...")

call_command(
    "loaddata",
    str(fixture),
    database="default",
)

print("Data transfer completed!")