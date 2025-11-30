# app.py
from tools import ExpenseBook

book = ExpenseBook('exp.csv')
book.add('14-08-2025','Groceries','Food',650)
book.add('15-08-2025','Uber','Travel',220)
book.add('16-08-2025','Movie','War2',300)

s = book.summary()
print('Total:', s['total'], '| Avg:', round(s['avg'],1))
print('By category:', s['by_cat'])
print('Biggest:', s['big']['item'], s['big']['amt'])

