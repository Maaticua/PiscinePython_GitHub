class calculator:
    """calculator class to apply scalar operations to a vector."""

    def __init__(self, vector):
        """initialize the calculator with a vector."""
        self.vector = vector

    def __add__(self, object) -> None:
        """add a scalar to each element of the vector and print it."""
        self.vector = [x + object for x in self.vector]
        print(self.vector)

    def __mul__(self, object) -> None:
        """multiply each element of the vector by a scalar and print it."""
        self.vector = [x * object for x in self.vector]
        print(self.vector)

    def __sub__(self, object) -> None:
        """subtract a scalar from each element of the vector and print it."""
        self.vector = [x - object for x in self.vector]
        print(self.vector)

    def __truediv__(self, object) -> None:
        """divide each element of the vector by a scalar and print it."""
        if object == 0:
            print("Error: Division by zero is not allowed.")
            return
        self.vector = [x / object for x in self.vector]
        print(self.vector)


def main():
    """Main entry point for local tests."""
    pass


if __name__ == "__main__":
    main()
