from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """Representing the false king Joffrey Baratheon."""

    def __init__(self, first_name, is_alive=True):
        """Initialize a King character."""
        super().__init__(first_name, is_alive)

    @property
    def eyes(self):
        """Return the king's eye color."""
        return self.__dict__["eyes"]

    @eyes.setter
    def eyes(self, eye_color):
        """Set the king's eye color."""
        self.__dict__["eyes"] = eye_color

    @property
    def hairs(self):
        """Return the king's hair color."""
        return self.__dict__["hairs"]

    @hairs.setter
    def hairs(self, hair_color):
        """Set the king's hair color."""
        self.__dict__["hairs"] = hair_color

    def set_eyes(self, eye_color):
        """Set the king's eye color via the eyes property."""
        self.eyes = eye_color

    def set_hairs(self, hair_color):
        """Set the king's hair color via the hairs property."""
        self.hairs = hair_color

    def get_eyes(self):
        """Get the king's eye color via the eyes property."""
        return self.eyes

    def get_hairs(self):
        """Get the king's hair color via the hairs property."""
        return self.hairs


def main():
    """Main entry point for local tests."""
    pass


if __name__ == "__main__":
    main()
