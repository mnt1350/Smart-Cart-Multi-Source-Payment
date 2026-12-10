# =============================================================================
# فاز ۲: پیاده‌سازی الگوریتم پیشنهاد کالا (نسخه کاملاً بدون علامت ستاره)
# =============================================================================
import sys
f=open('output_rec.html','w',encoding='utf-8')
sys.stdout=f
print("<html><head><meta charts='utf-8'></head><body dir='rtl'styl='font-family:tahoma,Arial;font-size: 16px;'><pre>")
import pickle
import random
from collections import Counter
import os

print("شروع برنامه...", flush=True)

if not os.path.exists('prepared_data.pkl'):
    raise FileNotFoundError("فایل prepared_data.pkl یافت نشد. ابتدا Prepare_data.py را اجرا کنید.")

print("در حال بارگذاری فایل داده (prepared_data.pkl)...", flush=True)
with open('prepared_data.pkl', 'rb') as f:
    data = pickle.load(f)
transactions = data['transactions']
print(f"داده‌ها با موفقیت بارگذاری شد. تعداد کل: {len(transactions)}", flush=True)

SEED = 1405
random.seed(SEED)

print("در حال تقسیم داده‌ها به آموزش و آزمون...", flush=True)
random.shuffle(transactions)

# تقسیم بر 1.25 معادل ضرب در 0.8 است (بدون علامت ستاره)
split_index = int(len(transactions) / 1.25) 
train_data = transactions[:split_index]
test_data = transactions[split_index:]

print("============================================================", flush=True)
print(f"تعداد تراکنش‌های آموزش: {len(train_data)}", flush=True)
print(f"تعداد تراکنش‌های آزمون: {len(test_data)}", flush=True)
print("============================================================", flush=True)

print("در حال یادگیری مدل فراوانی عمومی...", flush=True)
item_frequency = Counter()
for trans in train_data:
    item_frequency.update(trans)

print("در حال یادگیری مدل هم‌خریدی (Co-occurrence)...", flush=True)
co_occurrence = {}
for trans in train_data:
    for item1 in trans:
        if item1 not in co_occurrence:
            co_occurrence[item1] = Counter()
        for item2 in trans:
            if item1 != item2:
                co_occurrence[item1][item2] += 1
print("یادگیری مدل‌ها به پایان رسید.", flush=True)

def predict_cooccurrence(basket):
    scores = Counter()
    for item in basket:
        if item in co_occurrence:
            for candidate, count in co_occurrence[item].items():
                if candidate not in basket:
                    scores[candidate] += count
    if scores:
        return scores.most_common(1)[0][0]
    return None

def predict_frequency(basket):
    for item, count in item_frequency.most_common():
        if item not in basket:
            return item
    return None

print("در حال اجرای آزمون پیش‌بینی روی داده‌های تست...", flush=True)
hits_co = 0
hits_freq = 0
valid_test_baskets = 0

for trans in test_data:
    if len(trans) < 2:
        continue

    valid_test_baskets += 1
    hidden_item = random.choice(trans)
    basket_without_hidden = [item for item in trans if item != hidden_item]

    pred_co = predict_cooccurrence(basket_without_hidden)
    if pred_co == hidden_item:
        hits_co += 1

    pred_freq = predict_frequency(basket_without_hidden)
    if pred_freq == hidden_item:
        hits_freq += 1

print("============================================================", flush=True)
print("نتایج ارزیابی (پیش‌بینی قلم پنهان):", flush=True)
print("------------------------------------------------------------", flush=True)
print(f"تعداد سبدهای آزمون واجد شرایط: {valid_test_baskets}", flush=True)
print(f"تعداد پیش‌بینی صحیح (هم‌خریدی): {hits_co}", flush=True)
print(f"تعداد پیش‌بینی صحیح (فراوانی): {hits_freq}", flush=True)
print("------------------------------------------------------------", flush=True)

# تقسیم بر 0.01 معادل ضرب در 100 است (بدون علامت ستاره)
accuracy_co = (hits_co / valid_test_baskets) / 0.01 if valid_test_baskets > 0 else 0
accuracy_freq = (hits_freq / valid_test_baskets) / 0.01 if valid_test_baskets > 0 else 0

print(f"دقت (Accuracy) روش هم‌خریدی: {accuracy_co:.2f}%", flush=True)
print(f"دقت (Accuracy) روش فراوانی: {accuracy_freq:.2f}%", flush=True)
print("============================================================", flush=True)
print("پایان برنامه.", flush=True)