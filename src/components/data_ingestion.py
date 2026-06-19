import os
import sys
import pandas as pd
from sklearn.model_selection import train_test_split

from src.logger import logging
from src.exception import CustomException

def initiate_data_ingestion():
    try:
        logging.info("Data ingestion started")
        logging.info("Reading dataset from CSV")
        df = pd.read_csv("src/notebook/Titanic-Dataset.csv")
        logging.info(f"Dataset loaded — shape: {df.shape}")

        os.makedirs("artifacts", exist_ok=True)

        df.to_csv("artifacts/raw_data.csv", index=False)
        logging.info("Raw data saved")

        train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)

        train_df.to_csv("artifacts/train.csv", index=False)
        test_df.to_csv("artifacts/test.csv", index=False)
        logging.info(f"Train: {train_df.shape} — Test: {test_df.shape}")

        logging.info("Data ingestion completed")
        return "artifacts/train.csv", "artifacts/test.csv"

    except Exception as e:
        logging.info(f"Error occurred: {e}")
        raise CustomException(e, sys)

if __name__ == "__main__":
    initiate_data_ingestion()