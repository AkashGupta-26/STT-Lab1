"""
Simple script demonstrating class usage with Pylint compliance.
"""

def add(a, b):
    """Return the sum of two numbers."""
    return a + b

def multiply(a, b):
    """Return the product of two numbers."""
    return a * b

class myClass:
    """A simple class with a single value."""

    def __init__(self, value):
        """Initialize with a value."""
        self.value = value

    def get_value(self):
        """Return the stored value."""
        return self.value

    def update(self, new_value):
        """Update the stored value."""
        self.value = new_value

    def double(self):
        """Double the stored value."""
        self.value *= 2

    def print_value(self):
        """Print the stored value."""
        print(self.value)

class myClass2:
    """A class with two values."""

    def __init__(self, value1, value2):
        """Initialize with two values."""
        self.value1 = value1
        self.value2 = value2

    def update_values(self, new_value1, new_value2):
        """Update both stored values."""
        self.value1 = new_value1
        self.value2 = new_value2

    def print_values(self):
        """Print both stored values."""
        print(self.value1, self.value2)

if __name__ == "__main__":
    mc = myClass(10)
    mc.double()
    mc.print_value()
    mc.update(20)
    mc.print_value()

    mc2 = myClass2(30, 40)
    mc2.print_values()
    mc2.update_values(50, 60)
    mc2.print_values()
