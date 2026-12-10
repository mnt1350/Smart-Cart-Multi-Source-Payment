# =============================================================================
# فاز ۱: دریافت، پاک‌سازی و آماده‌سازی داده‌های واقعی خرید (نسخه نهایی و کامل)
# =============================================================================
import sys
f= open('output_prepare.html','w',encoding='utf-8')
sys.stdout=f
print("<html><head><meta charts='utf-8'></head><body dir='rtl'styl='font-family:tahoma,Arial;font-size: 16px;'><pre>")
import pandas as pd
import numpy as np
import random
import os
import pickle

# ۱. تنظیم بذر تصادفی ثابت
SEED = 1405
random.seed(SEED)
np.random.seed(SEED)

# ۲. بارگذاری داده واقعی
DATA_PATH = 'data.csv'

if not os.path.exists(DATA_PATH):
    raise FileNotFoundError(f"فایل {DATA_PATH} یافت نشد. لطفاً آن را در همین پوشه قرار دهید.")

df_raw = pd.read_csv(DATA_PATH, header=0, sep=',', dtype=str)

# ۳. پاک‌سازی و تبدیل به لیست تراکنش‌ها
transactions = []
for index, row in df_raw.iterrows():
    items = row.iloc[1:].dropna().tolist()
    items = [item.strip() for item in items if item.strip() != '']
    if len(items) > 0:
        transactions.append(items)

# ۴. استخراج لیست تمام کالاها
all_items = set()
for trans in transactions:
    all_items.update(trans)
all_items = sorted(list(all_items))

# ۵. تولید داده‌های مالی مصنوعی
item_prices = {}
for item in all_items:
    item_prices[item] = random.randint(10_000, 500_000)

transaction_totals = []
for trans in transactions:
    total = sum(item_prices[item] for item in trans)
    transaction_totals.append(total)

budgets = [max(50_000, int(total * random.uniform(0.8, 1.5))) for total in transaction_totals]

account_limits = []
for _ in range(len(transactions)):
    acc1 = random.randint(50_000, 300_000)
    acc2 = random.randint(50_000, 300_000)
    acc3 = random.randint(50_000, 200_000)
    account_limits.append([acc1, acc2, acc3])

# ۶. ساخت جدول ۱۰ سطری برای مقاله (جدول ۲)
sample_data = []
for i in range(min(10, len(transactions))):
    sample_data.append({
        'شناسه تراکنش': i + 1,
        'اقلام خریداری‌شده (داده واقعی)': ', '.join(transactions[i]),
        'مبلغ کل سبد (تومان)': transaction_totals[i],
        'بودجه مشتری (تومان)': budgets[i],
        'سقف حساب 1 (تومان)': account_limits[i][0],
        'سقف حساب 2 (تومان)': account_limits[i][1],
        'سقف حساب 3 (تومان)': account_limits[i][2],
        'وضعیت تسویه (شبیه‌سازی)': 'تسویه کامل' if sum(account_limits[i]) >= transaction_totals[i] else 'کسری بودجه'
    })
df_sample = pd.DataFrame(sample_data)

# ۷. ساخت جدول کامل ۹۸۳۵ سطری برای اکسل
all_data = []
for i in range(len(transactions)):
    all_data.append({
        'شناسه تراکنش': i + 1,
        'اقلام خریداری‌شده': ', '.join(transactions[i]),
        'مبلغ کل سبد': transaction_totals[i],
        'بودجه مشتری': budgets[i],
        'سقف حساب 1': account_limits[i][0],
        'سقف حساب 2': account_limits[i][1],
        'سقف حساب 3': account_limits[i][2],
        'وضعیت تسویه': 'تسویه کامل' if sum(account_limits[i]) >= transaction_totals[i] else 'کسری بودجه'
    })
df_all = pd.DataFrame(all_data)

# ۸. ذخیره فایل‌های اکسل
df_sample.to_csv('table_2_data.csv', index=False, encoding='utf-8-sig')
df_all.to_csv('all_records_data.csv', index=False, encoding='utf-8-sig')

print("فایل‌های اکسل با موفقیت ذخیره شدند.")

# ۹. ذخیره داده‌ها برای کدهای بعدی (recommendation و simulation)
with open('prepared_data.pkl', 'wb') as f:
    pickle.dump({
        'transactions': transactions,
        'item_prices': item_prices,
        'transaction_totals': transaction_totals,
        'budgets': budgets,
        'account_limits': account_limits,
        'all_items': all_items
    }, f)

print("فایل prepared_data.pkl برای استفاده در مراحل بعدی ذخیره شد.")
print("پایان برنامه.")