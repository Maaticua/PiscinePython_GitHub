from load_csv import load
import matplotlib.pyplot as plt


def parse_popu(val):
    """ convert the pop format in float """

    if val is None:
        print("Value is None. Cannot convert to float.")
        return
    try:
        s = str(val).strip().lower()
        if s.endswith("b"):
            return float(s[:-1]) * 1_000_000_000
        elif s.endswith("m"):
            return float(s[:-1]) * 1_000_000
        elif s.endswith("k"):
            return float(s[:-1]) * 1_000
        else:
            return float(val)
    except Exception as e:
        print(f"Error converting to float: {e}")


def print_populations(df):
    """ print and compare the population of France and Belgium """

    if df is None:
        print("DataFrame is None. Cannot plot population.")
        return
    try:
        data_Blg_raw = df[df['country'] == 'Belgium']
        if data_Blg_raw.empty:
            print("No data found for Belgium.")
            return
        data_Blg = data_Blg_raw.drop(columns=['country']).loc[:, '1800':'2050']
        date_belgium_int = data_Blg.columns.astype(int)

        data_Fr_raw = df[df['country'] == 'France']
        if data_Fr_raw.empty:
            print("No data found for France.")
            return
        data_fr = data_Fr_raw.drop(columns=['country']).loc[:, '1800':'2050']
        date_france_int = data_fr.columns.astype(int)

        pop_belgium = [parse_popu(i) for i in data_Blg.values.flatten()]
        pop_france = [parse_popu(i) for i in data_fr.values.flatten()]

        plt.plot(date_france_int, pop_france)
        plt.plot(date_belgium_int, pop_belgium)
        plt.legend(["France", "Belgium"], loc="lower right")
        plt.title("Population Projections")
        plt.xlabel("Year")
        plt.ylabel("Population")
        plt.yticks([20_000_000, 40_000_000, 60_000_000], ["20M", "40M", "60M"])
        plt.show()

    except Exception as e:
        print(f"Error plotting population: {e}")


def main():
    """ main function """
    df = load("population_total.csv")
    print_populations(df)


if __name__ == "__main__":
    main()
