"""produces an iterator of the Fibonacci series for a given value."""

class Fibonacci:
    """produces an iterator of the Fibonacci series for a given value."""
    def __init__(self,stop):
        """requires a stop value"""
        if not isinstance(stop,int):
            raise ValueError("Fibonacci length must be an integer")

        self.stop = stop
        self.current_value = 0
        self.fibonacci_value = -1
        self.previous_value = 0

    def __iter__(self):
        """Returns the instance object which is an iterator"""
        return self

    def __next__(self):
        """Defines the instance object as an iterator"""

        if self.current_value > self.stop: #check if iteration should continue
            raise StopIteration

        if self.current_value <= 1: #first addition needs to be set to 1
            self.current_value += 1 #add to iteration counter
            self.fibonacci_value += 1 #add to the fibonacci value

        else:
            sum_to_add = self.previous_value
            self.previous_value = self.fibonacci_value  # update value to add next iteration
            self.current_value += 1
            self.fibonacci_value += sum_to_add


        return self.fibonacci_value #return the fibonacci value
