"""produces an iterator of the Fibonacci series for a given value."""

class Fibonacci:
    """produces an iterator of the Fibonacci series for a given value."""
    def __init__(self,stop):
        """requires a stop value"""
        if not isinstance(stop,int):
            raise ValueError("Fibonacci length must be an integer")

        self.stop = stop
