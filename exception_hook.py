import sys
import traceback

LAST_EXCEPTION = None

def exception_handler(exc_type, exc_value, exc_tb):
    global LAST_EXCEPTION
    LAST_EXCEPTION = "".join(
        traceback.format_exception(exc_type, exc_value, exc_tb)
    )

    # still print the error normally
    traceback.print_exception(exc_type, exc_value, exc_tb)

sys.excepthook = exception_handler
