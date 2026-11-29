from etl_pipeline import run_pipeline

if __name__ == "__main__":

    result = run_pipeline()

    print(result.head())