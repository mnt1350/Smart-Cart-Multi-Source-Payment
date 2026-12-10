# =============================================================================
# فاز ۳: شبیه‌سازی مالی و تخصیص چندمنبعی (بدون علامت ستاره)
# =============================================================================
import sys
f=open('output_sim.html' , 'w' , encoding='utf-8')
sys.stdout=f
print("<html><head><meta charset='utf-8'></head><body dir='rtl' style='font-family: Tahmoa, Arial; font-size: 16px;'><pre>")
import pickle
import os
import random

print("شروع شبیه‌سازی مالی...", flush=True)

if not os.path.exists('prepared_data.pkl'):
    raise FileNotFoundError("فایل prepared_data.pkl یافت نشد.")

with open('prepared_data.pkl', 'rb') as f:
    data = pickle.load(f)

transactions = data['transactions']
transaction_totals = data['transaction_totals']
budgets = data['budgets']
account_limits = data['account_limits']

# تنظیم بذر تصادفی برای پذیرش سبد اصلاح‌شده
SEED = 1405
random.seed(SEED)

full_settlement = 0
unsettled = 0
modified_accepted = 0

print(f"تعداد کل سناریوها: {len(transactions)}", flush=True)

for i in range(len(transactions)):
    total_amount = transaction_totals[i]
    budget = budgets[i]
    capacity = sum(account_limits[i])

    # شرط تسویه کامل: مبلغ سبد نباید از بودجه و مجموع ظرفیت حساب‌ها بیشتر باشد
    if total_amount <= budget and total_amount <= capacity:
        full_settlement += 1
    else:
        unsettled += 1
        # شبیه‌سازی پذیرش سبد اصلاح‌شده (با احتمال ۶۰ درصد)
        if random.random() < 0.60:
            modified_accepted += 1

print("============================================================", flush=True)
print("نتایج شبیه‌سازی مالی:", flush=True)
print("------------------------------------------------------------", flush=True)
print(f"تسویه کامل (موفق): {full_settlement}", flush=True)
print(f"تسویه نشده (کسری): {unsettled}", flush=True)
print(f"سبد اصلاح شده با پذیرش (شبیه‌سازی): {modified_accepted}", flush=True)
print("============================================================", flush=True)
print("این اعداد را برای پر کردن بخش «ب» جدول ۳ یادداشت کنید.", flush=True)
print("پایان برنامه.", flush=True)
print("</pre></body></html>")
sys.stdout = sys.__stdout__
f.close()