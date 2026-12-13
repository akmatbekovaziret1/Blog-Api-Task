import os
from dotenv import load_dotenv

load_dotenv()

if os.environ.get("DJANGO_DEBUG", "False") == "True":
    from .development import *
else:
    from .production import *