from load_csv import load
import matplotlib.pyplot as plt


def print_life_exp_fr(df):
    """ print the life expectancy of France from 1960 to 2019 """

    if df is None:
        print("DataFrame is None. Cannot plot life expectancy.")
        return
    try:

        data_france_raw = df[df['country'] == 'France']
        if data_france_raw.empty:
            print("No data found for France.")
            return
        data_fr = data_france_raw.drop(columns=['country'])
        date_france_int = data_fr.columns.astype(int)
        life_exp_france = data_fr.values.flatten()
        plt.plot(date_france_int, life_exp_france)
        plt.title("France Life expectancy Projections")
        plt.xlabel("Year")
        plt.ylabel("Life Expectancy")
        plt.show()
    except Exception as e:
        print(f"Error plotting life expectancy: {e}")


def main():
    """ main function """
    df = load("life_expectancy_years.csv")
    print_life_exp_fr(df)


if __name__ == "__main__":
    main()
