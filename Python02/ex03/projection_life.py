from load_csv import load
import matplotlib.pyplot as plt
import pandas as pd


def parse_nbr(val):
    """ convert the "k, M, B" format in float """

    if val is None:
        print("cannot convert to float.")
        return None
    try:
        s = str(val).strip().lower()
        if s.endswith("b"):
            return float(s[:-1]) * 1_000_000_000
        elif s.endswith("m"):
            return float(s[:-1]) * 1_000_000
        elif s.endswith("k"):
            return float(s[:-1]) * 1_000
        else:
            return float(s)
    except Exception as e:
        print(f"Error converting to float: {e}")
        return None


def pib_n_life_expectancy(df_pib, df_life):
    """ plot the PIB and life expectancy for the year 1900 """
    if df_pib is None or df_life is None:
        print("DataFrame is None.")
        return
    try:
        if (
            'country' not in df_pib.columns
            or '1900' not in df_pib.columns
            or 'country' not in df_life.columns
            or '1900' not in df_life.columns
        ):
            print("Missing required columns.")
            return

        merged = pd.merge(
            df_pib[['country', '1900']],
            df_life[['country', '1900']],
            on='country'
        )

        pib = [parse_nbr(i) for i in merged['1900_x']]
        life_expectancy = [parse_nbr(i) for i in merged['1900_y']]

        plt.scatter(pib, life_expectancy)
        plt.title("1900")
        plt.xlabel("Gross domestic product")
        plt.ylabel("Life Expectancy")
        plt.xscale("log")
        plt.xticks([300, 1000, 10000], ["300", "1k", "10k"])
        plt.show()

    except Exception as e:
        print(f"Error: {e}")


def main():
    """ main function """
    df_pib = load(
        "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
    )
    df_life = load("life_expectancy_years.csv")
    pib_n_life_expectancy(df_pib, df_life)


if __name__ == "__main__":
    main()
