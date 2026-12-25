import pandas as pd
from src.reporter import DataFrameReporter

def main():
    data = pd.read_csv('./data/payments.csv')
    data_reporter = DataFrameReporter()
    data_reporter.show_report(data)
    
if __name__ == '__main__': 
    main() 