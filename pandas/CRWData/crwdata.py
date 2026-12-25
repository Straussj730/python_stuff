import pandas as pd


def main():
    #print(f"{pd.DataFrame({'Yes': [50,21], 'No': [131,2]}, index = [1,2])}")
    print(f"{pd.Series([1,2,3,4,5], index = [1,2,3,4,5], name = 'numbers')}")
main()