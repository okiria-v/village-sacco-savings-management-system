import logging

def setup_logging():
    """
    Configure basic logging for the SACCO system.
    You can call setup_logging() at the start of sacco_app.py
    to enable consistent logging across the app.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s"
    )

