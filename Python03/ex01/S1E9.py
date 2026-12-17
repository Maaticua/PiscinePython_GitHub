from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract base class representing a character."""

    @abstractmethod
    def __init__(self, first_name, is_alive=True):
        """init character with first name and alive status"""
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """set the character alive status to False"""
        self.is_alive = False


class Stark(Character):
    """class representing a member of house stark"""

    def __init__(self, first_name, is_alive=True):
        """init a stark character with a name and alive status"""
        super().__init__(first_name, is_alive)


def main():
    """main"""
    pass


if __name__ == "__main__":
    main()
