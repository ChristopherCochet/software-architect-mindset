import sqlite3
import pandas as pd


# Step 1: Read data from a CSV file
def read_csv(file_name: str) -> pd.DataFrame:
    df = pd.read_csv(file_name)
    return df


# Step 2: Data Cleaning
def clean_data(dataframe: pd.DataFrame) -> pd.DataFrame:
    # Remove rows where Age or Salary is missing
    dataframe.dropna(subset=["Age", "Salary"], inplace=True)
    return dataframe


# Step 3: Data Transformation
def transform_data(dataframe: pd.DataFrame) -> pd.DataFrame:
    # Add a new column that is Salary / Age
    dataframe["Salary_per_Age"] = dataframe["Salary"] / dataframe["Age"]
    return dataframe


# Step 4: Store in SQLite database
def store_in_sqlite(dataframe: pd.DataFrame, db_name: str, table_name: str) -> None:
    conn = sqlite3.connect(db_name)
    dataframe.to_sql(table_name, conn, if_exists="replace", index=False)


# The pipeline function to combine the individual steps
def data_processing_pipeline(file_name: str, db_name: str, table_name: str) -> None:
    data = read_csv(file_name)
    steps = [clean_data, transform_data]

    for step in steps:
        data = step(data)

    print(data)

    store_in_sqlite(data, db_name, table_name)


def main() -> None:
    file_name = "data.csv"
    db_name = "sample.db"
    table_name = "EmployeeData"

    data_processing_pipeline(file_name, db_name, table_name)


if __name__ == "__main__":
    main()
