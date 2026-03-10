from service import AlertCorrelator


def run() -> None:
    """Entry point that triggers an ImportError at import time.

    This file expects `AlertCorrelator` to be defined in service.py, but that
    symbol does not exist there. Running this module will raise:

        ImportError: cannot import name 'AlertCorrelator' from 'service'
    """
    correlator = AlertCorrelator()  # pragma: no cover
    print(correlator)


if __name__ == "__main__":  # pragma: no cover
    run()

