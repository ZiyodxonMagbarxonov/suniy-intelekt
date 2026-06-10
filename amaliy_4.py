"""
Amaliy mashg'ulot - 4
Mavzu: Ma'lumotlarni siqish (Data Compression).
       Ma'lumotlarni qidirish algoritmlari (Data Search).

Topshiriqlar:
1. Ma'lumotlarni siqishga misol keltiring va dasturda aks etishi kerak.
2. Siqilgan faylni ochish va uni tekshirish va hulosalarni aks ettirish.
"""

import gzip
import shutil
import zlib
import os
import time

# =====================================================================
# 1-TOPSHIRIQ: Ma'lumotlarni siqish (Data Compression)
# =====================================================================

print("=" * 70)
print("1-TOPSHIRIQ: Ma'lumotlarni siqish (Data Compression)")
print("=" * 70)

# --- Gzip bilan siqish ---
print("\n--- 1.1 GZIP yordamida siqish ---")

# Asl ma'lumot yaratish
original_text = """Sun'iy intellekt (AI) — bu mashinalar va kompyuter dasturlarining 
inson aqliy qobiliyatlarini taqlid qilish va bajarish qobiliyatidir.
AI keng qo'llaniladi: tibbiyot, ta'lim, transport, moliya va boshqa sohalarda.
Mashinali o'qitish (Machine Learning) — AI ning muhim yo'nalishi bo'lib,
kompyuterga ma'lumotlardan o'rganish va bashorat qilish imkonini beradi.
Chuqur o'qitish (Deep Learning) — neyron tarmoqlarga asoslangan usul.
""" * 50  # Ma'lumotni ko'paytirish

original_data = original_text.encode('utf-8')

# Faylga yozish
with open('original_data.txt', 'wb') as f:
    f.write(original_data)

original_size = len(original_data)
print(f"Asl ma'lumot hajmi: {original_size} bayt")

# Gzip bilan siqish
with open('original_data.txt', 'rb') as f_in:
    with gzip.open('compressed_data.txt.gz', 'wb') as f_out:
        shutil.copyfileobj(f_in, f_out)

compressed_size = os.path.getsize('compressed_data.txt.gz')
compression_ratio = (1 - compressed_size / original_size) * 100
print(f"Siqilgan ma'lumot hajmi (Gzip): {compressed_size} bayt")
print(f"Siqish darajasi: {compression_ratio:.2f}%")

# --- Zlib bilan siqish ---
print("\n--- 1.2 ZLIB yordamida siqish ---")

zlib_compressed = zlib.compress(original_data)
zlib_size = len(zlib_compressed)
zlib_ratio = (1 - zlib_size / original_size) * 100
print(f"Asl hajm: {original_size} bayt")
print(f"Siqilgan hajm (Zlib): {zlib_size} bayt")
print(f"Siqish darajasi: {zlib_ratio:.2f}%")

# --- Turli siqish darajalari ---
print("\n--- 1.3 Turli siqish darajalari bilan solishtirish ---")
print(f"{'Daraja':<10} {'Hajm (bayt)':<15} {'Siqish %':<12} {'Vaqt (ms)':<12}")
print("-" * 50)

for level in range(1, 10):
    start_time = time.time()
    compressed = zlib.compress(original_data, level)
    elapsed = (time.time() - start_time) * 1000
    ratio = (1 - len(compressed) / original_size) * 100
    print(f"{level:<10} {len(compressed):<15} {ratio:<12.2f} {elapsed:<12.4f}")


# =====================================================================
# 2-TOPSHIRIQ: Siqilgan faylni ochish va tekshirish
# =====================================================================

print("\n" + "=" * 70)
print("2-TOPSHIRIQ: Siqilgan faylni ochish va tekshirish")
print("=" * 70)

# Gzip faylni ochish
print("\n--- 2.1 Gzip faylni ochish ---")
with gzip.open('compressed_data.txt.gz', 'rb') as f:
    decompressed_data = f.read()

decompressed_size = len(decompressed_data)
print(f"Ochilgan ma'lumot hajmi: {decompressed_size} bayt")

# Asl ma'lumot bilan solishtirish
is_equal = original_data == decompressed_data
print(f"Asl ma'lumot bilan bir xilmi: {is_equal}")
print(f"Asl hajm: {original_size} bayt")
print(f"Ochilgan hajm: {decompressed_size} bayt")

# Zlib ni ochish
print("\n--- 2.2 Zlib siqilgan ma'lumotni ochish ---")
zlib_decompressed = zlib.decompress(zlib_compressed)
is_zlib_equal = original_data == zlib_decompressed
print(f"Zlib ochilgan hajm: {len(zlib_decompressed)} bayt")
print(f"Asl ma'lumot bilan bir xilmi: {is_zlib_equal}")

# Ochilgan ma'lumotni ko'rsatish
print("\n--- 2.3 Ochilgan ma'lumotning bir qismi ---")
decoded_text = decompressed_data.decode('utf-8')
print(decoded_text[:300])
print("...")


# =====================================================================
# 3-QISM: Ma'lumotlarni qidirish algoritmlari (Data Search)
# =====================================================================

print("\n" + "=" * 70)
print("QOSHIMCHA: Ma'lumotlarni qidirish algoritmlari")
print("=" * 70)

# --- Chiziqli qidirish (Linear Search) ---
print("\n--- 3.1 Chiziqli qidirish (Linear Search) ---")

def linear_search(arr, target):
    """Chiziqli qidirish - har bir elementni tekshiradi"""
    comparisons = 0
    for i in range(len(arr)):
        comparisons += 1
        if arr[i] == target:
            return i, comparisons
    return -1, comparisons

data = [15, 23, 8, 42, 16, 4, 33, 27, 11, 39, 50, 7, 29, 18, 35]
target = 27

index, comps = linear_search(data, target)
print(f"Massiv: {data}")
print(f"Qidirilayotgan element: {target}")
print(f"Topilgan indeks: {index}")
print(f"Solishtirish soni: {comps}")


# --- Ikkilik qidirish (Binary Search) ---
print("\n--- 3.2 Ikkilik qidirish (Binary Search) ---")

def binary_search(arr, target):
    """Ikkilik qidirish - tartiblangan massiv uchun"""
    left, right = 0, len(arr) - 1
    comparisons = 0
    
    while left <= right:
        comparisons += 1
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid, comparisons
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1, comparisons

sorted_data = sorted(data)
target = 27

index, comps = binary_search(sorted_data, target)
print(f"Tartiblangan massiv: {sorted_data}")
print(f"Qidirilayotgan element: {target}")
print(f"Topilgan indeks: {index}")
print(f"Solishtirish soni: {comps}")


# --- Tezlikni solishtirish ---
print("\n--- 3.3 Algoritmlar tezligini solishtirish ---")

import random
big_data = sorted(random.sample(range(1, 100000), 10000))
target = big_data[7777]

start = time.time()
lin_idx, lin_comps = linear_search(big_data, target)
lin_time = (time.time() - start) * 1000

start = time.time()
bin_idx, bin_comps = binary_search(big_data, target)
bin_time = (time.time() - start) * 1000

print(f"{'Algoritm':<25} {'Solishtirish':<15} {'Vaqt (ms)':<12}")
print("-" * 52)
print(f"{'Chiziqli qidirish':<25} {lin_comps:<15} {lin_time:<12.4f}")
print(f"{'Ikkilik qidirish':<25} {bin_comps:<15} {bin_time:<12.4f}")


# Tozalash
if os.path.exists('original_data.txt'):
    os.remove('original_data.txt')
if os.path.exists('compressed_data.txt.gz'):
    os.remove('compressed_data.txt.gz')

print("\n" + "=" * 70)
print("XULOSA:")
print("- Ma'lumotlarni siqish Gzip va Zlib yordamida amalga oshirildi")
print("- Siqilgan ma'lumotlar muvaffaqiyatli ochildi va tekshirildi")
print("- Chiziqli va ikkilik qidirish algoritmlari taqqoslandi")
print("- Ikkilik qidirish chiziqli qidirishdan ancha tezroq ishlaydi")
print("=" * 70)
