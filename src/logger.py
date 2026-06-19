import os
from datetime import datetime
import logging

LOG_FILE = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"

LOGS_path = os.path.join(os.getcwd(), "LOGS")
os.makedirs(LOGS_path, exist_ok=True)

LOGS_PATH_FILE = os.path.join(LOGS_path, LOG_FILE)

logging.basicConfig(
    filename=LOGS_PATH_FILE,
    format="[%(asctime)s] %(lineno)d %(name)s %(levelname)s %(message)s",
    level=logging.INFO,
    force=True        # ← yeh add karo
)