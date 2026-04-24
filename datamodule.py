import pandas as pd

class DataAnalyzer:
    def __init__(self):
        self.df = None

    def load_csv(self, file):
        self.df = pd.read_csv(file)

    def summary(self):
        return self.df.describe()

    def missing_values(self):
        return self.df.isnull().sum()

    def correlation(self):
        return self.df.corr(numeric_only=True)