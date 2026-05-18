import logging
logging.basicConfig(
    filename="data/logs/pipline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
    )
logger = logging.getLogger()