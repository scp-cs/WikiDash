import logging

LOGGER_FORMAT_STR = '[%(asctime)s][%(name)s][%(levelname)s]: %(message)s'

def create_logger(name: str | None) -> logging.Logger:
    """
    Create a logger with the specified name, `None` as name sets up output on the root logger.

    Only the root logger gets a handler: named loggers propagate to it, so a handler
    of their own would print every message twice.
    """
    log = logging.getLogger(name)
    log.setLevel(logging.INFO)
    if name is None and not log.handlers:
        handler_st = logging.StreamHandler()
        handler_st.setFormatter(logging.Formatter(LOGGER_FORMAT_STR))
        log.addHandler(handler_st)
    return log