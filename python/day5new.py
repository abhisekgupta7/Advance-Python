import logging
logging.basicConfig(level=logging.DEBUG,format="%(asctime)s %(levelname)s %(message)s",filename="day.log",filemode="a")

logging.debug("THIS IS A DEBUG VALUE")
logging.info("THIS IS A INFO")
logging.warning("THIS IS A WARNING ")
logging.error("THIS IS A ERROR VALUE")
logging.critical("THIS IS CRITICAL DANGER!")
