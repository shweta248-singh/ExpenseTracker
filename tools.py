         # tools.py
import os, pandas as pd

class ExpenseBook:
    def __init__(self, path):
        self.path, self.cols = path, ['date','item','cat','amt']
        if not os.path.exists(path): pd.DataFrame(columns=self.cols).to_csv(path,index=False)
    def add(self, date, item, cat, amt):
        df = pd.read_csv(self.path)
        df.loc[len(df)] = [date,item,cat,amt]; df.to_csv(self.path,index=False)
    def summary(self):
        df = pd.read_csv(self.path)
        return {
            'total': float(df['amt'].sum()),
            'by_cat': df.groupby('cat')['amt'].sum().to_dict(),
            'avg': float(df['amt'].mean()),
            'big': df.loc[df['amt'].idxmax()].to_dict()
        }
    
    