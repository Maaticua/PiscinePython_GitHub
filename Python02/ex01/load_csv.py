import pandas as pd


def check_csv(path: str) -> bool:
    """ check if a csv file is valid """

    if not isinstance(path, str):
        print("Path must be a string.")
        return False
    try:
        if not path.lower().endswith(".csv"):
            print("File is not a CSV file.")
            return False

    except Exception as e:
        print(f"Error checking CSV file: {e}")
        return False
    return True


def load(path: str) -> pd.DataFrame:
    """ load a csv file and return a pandas DataFrame """

    try:
        check = check_csv(path)
        if not check:
            return None

        doc = pd.read_csv(path)
        if doc.empty:
            print("CSV file is empty.")
            return None
        print(
            f"Loading dataset of dimensions ({doc.shape[0]}, {doc.shape[1]})")
        return doc

    except Exception as e:
        print(f"Error loading CSV file: {e}")
        return None


def main():
    """ main function """
    df = load("life_expectancy_years.csv")
    if df is None:
        print("Failed to load the CSV file.")
    else:
        print(df)


if __name__ == "__main__":
    main()
