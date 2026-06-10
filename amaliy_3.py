"""
Amaliy mashg'ulot - 3
Mavzu: Ma'lumotlarni tayyorlash (Data Preparation).
       Ma'lumotlarni tozalash (Data Cleaning) yordamida kerakli ma'lumotlarni ajratib olish.

Topshiriqlar:
1. Guruh ro'yhati ma'lumotlarni tayyorlang va pandas va numpy kutubxonalari yordamida taxrirlang.
2. Mashina markalari ma'lumotlarini tayyorlang va pandas va numpy kutubxonalari yordamida taxrirlang.
"""

import pandas as pd
import numpy as np

# =====================================================================
# 1-TOPSHIRIQ: Guruh ro'yhati ma'lumotlarini tayyorlash va taxrirlash
# =====================================================================

print("=" * 70)
print("1-TOPSHIRIQ: Guruh ro'yhati ma'lumotlarini tayyorlash")
print("=" * 70)

# Guruh ro'yhati ma'lumotlarini yaratish
guruh_data = {
    'ID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10],
    'Ism': ['Alisher', 'Bobur', 'Charos', 'Dilshod', 'Eldor',
            'Farida', 'Gulnora', 'Hamid', 'Iroda', 'Jasur', 'Jasur'],
    'Familiya': ['Karimov', 'Raximov', 'Salimova', 'Toshmatov', 'Umarov',
                 'Xolmatova', 'Yusupova', 'Zokirov', 'Azimova', 'Boboyev', 'Boboyev'],
    'Yosh': [20, 21, np.nan, 22, 19, 20, np.nan, 23, 21, 20, 20],
    'Kurs': [2, 3, 2, 4, 1, 2, 3, 4, 3, 2, 2],
    'GPA': [3.5, np.nan, 4.0, 3.2, 3.8, np.nan, 3.6, 3.9, 4.2, 3.1, 3.1],
    'Fakultet': ['IT', 'Matematika', 'IT', 'Fizika', 'IT',
                 'Matematika', 'Kimyo', 'IT', 'Fizika', 'IT', 'IT']
}

df_guruh = pd.DataFrame(guruh_data)

print("\nAsl ma'lumotlar:")
print(df_guruh)
print(f"\nMa'lumotlar o'lchami: {df_guruh.shape}")

# 1. Noto'g'ri yoki bo'sh qiymatlarni ko'rish
print("\n--- Yo'q (null) qiymatlarni tekshirish ---")
print(df_guruh.isnull().sum())

# 2. Bo'sh qiymatlarni to'ldirish
print("\n--- Bo'sh qiymatlarni to'ldirish ---")
df_guruh['Yosh'] = df_guruh['Yosh'].fillna(df_guruh['Yosh'].mean())
df_guruh['GPA'] = df_guruh['GPA'].fillna(df_guruh['GPA'].median())
print("Yosh - o'rtacha bilan, GPA - median bilan to'ldirildi")

# 3. Takroriy qiymatlarni olib tashlash
print(f"\n--- Takroriy qiymatlarni tekshirish ---")
print(f"Takroriy satrlar soni: {df_guruh.duplicated().sum()}")
df_guruh = df_guruh.drop_duplicates()
print("Takroriy satrlar olib tashlandi")

# 4. Ma'lumotlar turini tekshirish
print("\n--- Ma'lumotlar turlari ---")
print(df_guruh.dtypes)

# 5. Statistik tahlil
print("\n--- Asosiy statistika ---")
print(df_guruh.describe())

# 6. Kerakli atributlarni ajratish
df_guruh_tanlangan = df_guruh[['ID', 'Ism', 'Familiya', 'Yosh', 'GPA']]
print("\n--- Tanlangan ustunlar ---")
print(df_guruh_tanlangan)

# 7. Normallash (Yosh va GPA ni normallash)
print("\n--- Normallashtirilgan ma'lumotlar ---")
df_guruh['Yosh_norm'] = (df_guruh['Yosh'] - df_guruh['Yosh'].min()) / (df_guruh['Yosh'].max() - df_guruh['Yosh'].min())
df_guruh['GPA_norm'] = (df_guruh['GPA'] - df_guruh['GPA'].min()) / (df_guruh['GPA'].max() - df_guruh['GPA'].min())
print(df_guruh[['Ism', 'Yosh', 'Yosh_norm', 'GPA', 'GPA_norm']])

print("\n\nTozalangan guruh ro'yhati:")
print(df_guruh)


# =====================================================================
# 2-TOPSHIRIQ: Mashina markalari ma'lumotlarini tayyorlash va taxrirlash
# =====================================================================

print("\n" + "=" * 70)
print("2-TOPSHIRIQ: Mashina markalari ma'lumotlarini tayyorlash")
print("=" * 70)

# Mashina markalari ma'lumotlarini yaratish
mashina_data = {
    'ID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 3],
    'Marka': ['Toyota', 'BMW', 'Mercedes', 'Chevrolet', 'Hyundai',
              'Kia', 'Honda', 'Nissan', 'Ford', 'Volkswagen', 'Mercedes'],
    'Model': ['Camry', 'X5', 'C-Class', 'Malibu', 'Sonata',
              'K5', 'Civic', 'Altima', 'Focus', 'Passat', 'C-Class'],
    'Yil': [2020, 2019, np.nan, 2021, 2018, 2022, np.nan, 2020, 2017, 2023, np.nan],
    'Narx_USD': [25000, 55000, 45000, np.nan, 22000,
                 28000, 20000, np.nan, 15000, 35000, 45000],
    'Rang': ['Oq', 'Qora', 'Kumush', 'Ko\'k', 'Qizil',
             'Oq', 'Kulrang', 'Qora', 'Yashil', 'Oq', 'Kumush'],
    'Yurgan_km': [15000, 30000, np.nan, 5000, 45000,
                  2000, 60000, np.nan, 80000, 1000, np.nan],
    'Holati': ['Yaxshi', 'A\'lo', 'Yaxshi', 'Yangi', 'O\'rta',
               'Yangi', 'O\'rta', 'Yaxshi', 'Yomon', 'Yangi', 'Yaxshi']
}

df_mashina = pd.DataFrame(mashina_data)

print("\nAsl mashina ma'lumotlari:")
print(df_mashina)
print(f"\nMa'lumotlar o'lchami: {df_mashina.shape}")

# 1. Bo'sh qiymatlarni tekshirish
print("\n--- Yo'q (null) qiymatlarni tekshirish ---")
print(df_mashina.isnull().sum())

# 2. Bo'sh qiymatlarni to'ldirish
print("\n--- Bo'sh qiymatlarni to'ldirish ---")
df_mashina['Yil'] = df_mashina['Yil'].fillna(df_mashina['Yil'].median())
df_mashina['Narx_USD'] = df_mashina['Narx_USD'].fillna(df_mashina['Narx_USD'].mean())
df_mashina['Yurgan_km'] = df_mashina['Yurgan_km'].fillna(df_mashina['Yurgan_km'].median())
print("Yil - median, Narx - o'rtacha, Yurgan_km - median bilan to'ldirildi")

# 3. Takroriy satrlarni olib tashlash
print(f"\n--- Takroriy qiymatlarni tekshirish ---")
print(f"Takroriy satrlar soni: {df_mashina.duplicated().sum()}")
df_mashina = df_mashina.drop_duplicates()
print(f"Takroriy satrlar olib tashlandi. Qolgan satrlar: {len(df_mashina)}")

# 4. Ma'lumotlar turini o'zgartirish
df_mashina['Yil'] = df_mashina['Yil'].astype(int)
print(f"\nYil ustuni int turiga o'zgartirildi")

# 5. Statistik tahlil
print("\n--- Raqamli ustunlar statistikasi ---")
print(df_mashina.describe())

# 6. Guruplash va tahlil
print("\n--- Marka bo'yicha o'rtacha narx ---")
narx_guruh = df_mashina.groupby('Marka')['Narx_USD'].mean().sort_values(ascending=False)
print(narx_guruh)

# 7. Filtrlash
print("\n--- 2020 yildan keyin ishlab chiqarilgan mashinalar ---")
yangi_mashinalar = df_mashina[df_mashina['Yil'] >= 2020]
print(yangi_mashinalar[['Marka', 'Model', 'Yil', 'Narx_USD']])

# 8. Normallash
print("\n--- Narx va yurgan km normallashtirilgan ---")
df_mashina['Narx_norm'] = (df_mashina['Narx_USD'] - df_mashina['Narx_USD'].min()) / \
                           (df_mashina['Narx_USD'].max() - df_mashina['Narx_USD'].min())
df_mashina['Km_norm'] = (df_mashina['Yurgan_km'] - df_mashina['Yurgan_km'].min()) / \
                         (df_mashina['Yurgan_km'].max() - df_mashina['Yurgan_km'].min())
print(df_mashina[['Marka', 'Narx_USD', 'Narx_norm', 'Yurgan_km', 'Km_norm']])

print("\n\nYakuniy tozalangan mashina ma'lumotlari:")
print(df_mashina)

print("\n" + "=" * 70)
print("XULOSA: Har ikkala topshiriq muvaffaqiyatli bajarildi!")
print("- Bo'sh qiymatlar to'ldirildi")
print("- Takroriy satrlar olib tashlandi")
print("- Ma'lumotlar normallashtirildi")
print("- Statistik tahlil o'tkazildi")
print("=" * 70)
