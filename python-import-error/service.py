class Correlator:
    """Example class that *does not* match the imported name.

    main.py tries to import `AlertCorrelator` from this module, which will
    cause an ImportError because only `Correlator` is defined.
    """

    def __init__(self) -> None:
        self.name = "generic-correlator"

    def run(self) -> None:
        print(f"Running {self.name}")

