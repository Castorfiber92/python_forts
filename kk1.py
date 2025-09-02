import pandas as pd
import sqlite3
import logging

#Create a logger
logger = logging.getLogger(__name__)
#Set the overall level for the logger.
logger.setLevel(logging.DEBUG)
fh = logging.FileHandler("kk1/log_file.log")
fh.setLevel(logging.DEBUG)
formatter = logging.Formatter("[%(asctime)s][%(name)s][%(levelname)s] %(message)s")
fh.setFormatter(formatter)
logger.addHandler(fh)
logger.propagate = False
con = sqlite3.connect("kk1/data/color_data.db")

#Functions
def sum_color(df: pd.DataFrame, color: str) -> float:
    """Calculates the sum of the values corresponding to the color.
    Args:
    df: The input dataframe
    color: the color to filter by

    Returns:
    the sum of the value column for the specified color. 
    """
    try:
        filtered_df = df[df['color'] == color]
        color_sum = filtered_df['value'].sum()
        logger.info(f"Sum for color '{color}': {color_sum}")
        return color_sum
    except KeyError:
        logger.error(f"DataFrame is missing a required column.")
        return 0.0

def find_last_date(df: pd.DataFrame) -> pd.Timestamp:
    """Finds the most recent date in the date-column of the dataframe.
    Args:
    df: The input dataframe

    Returns:
    The most recent date as a timestamp object. 
    """
    try:
        df_copy = df.copy()
        df_copy['date'] = pd.to_datetime(df_copy['date'])
        most_recent_date = df_copy['date'].max()
        return most_recent_date
    except KeyError:
        logger.error("DataFrame is missing the 'date' column.")
        return None
    

def main():
    logger.info("Starting the data processing")

    try:
        #Load data from csv-file
        data = pd.read_csv('kk1/data/test_data.csv')
        logger.info(f"Loaded data from file")

        #Transform data
        #Sum's the colors corresponding values and creates a new DataFrame with the summary.
        data_red = sum_color(data, 'red')
        data_green = sum_color(data, 'green')
        data_yellow = sum_color(data, 'yellow')
        recent_date = find_last_date(data)

        if recent_date is None:
            logger.warning("No recent date found.")
            return
        
        color_data = pd.DataFrame({'color':['red', 'green', 'yellow'],
                                    'sum': [data_red, data_green, data_yellow],
                                    'date_added': [recent_date, recent_date, recent_date]})
        logger.info(f"Created summary DataFrame")

        color_data.to_sql("color_data", con, index=False, if_exists='append')
        logger.info(f"Added data to color_data.db")
   
    except FileNotFoundError as e:
        logger.error(f"A file was not found: {e}")
    except Exception as e:
        logger.error(f"An unexpected error occured: {e}")
if __name__ == "__main__":
    main()