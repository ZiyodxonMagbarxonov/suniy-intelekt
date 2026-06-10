"""
Amaliy mashg'ulot - 8
Mavzu: O'qituvchili o'qitish. Chiziqli regressiya uchun model qurish.
       Polinomial regressiya modellarini ishlab chiqish.
       Regressiya masalalarida regulyarizatsiya funksiyasini qo'llash.

Topshiriqlar:
1. Polinomial regressiya modellarini ishlab chiqing va uni tahlil qiling.
2. Regressiya masalalarida regulyarizatsiya funksiyasini qo'llashni tahlil qiling.
"""

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, Ridge, Lasso, ElasticNet
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from sklearn.pipeline import Pipeline
import warnings
warnings.filterwarnings('ignore')

# =====================================================================
# Ma'lumotlarni tayyorlash
# =====================================================================

print("=" * 70)
print("AMALIY 8: Regressiya modellari va regulyarizatsiya")
print("=" * 70)

np.random.seed(42)
n = 100

# Xususiyatlar yaratish
X1 = np.random.uniform(1, 10, n)      # Xususiyat 1 (masalan, uy maydoni x10 kv.m)
X2 = np.random.uniform(1, 5, n)       # Xususiyat 2 (masalan, xonalar soni)

# Nochiziqli munosabat bilan narx yaratish (polinomial)
y = 3 * X1**2 + 5 * X1 * X2 - 2 * X2**2 + 10 * X1 + 7 * X2 + 50 + np.random.normal(0, 15, n)

X = np.column_stack([X1, X2])

# Ma'lumotlarni bo'lish
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"\nMa'lumotlar:")
print(f"  Jami namunalar: {n}")
print(f"  O'qitish: {len(X_train)}, Test: {len(X_test)}")
print(f"  Xususiyatlar soni: {X.shape[1]}")


# =====================================================================
# 1-TOPSHIRIQ: Chiziqli va Polinomial regressiya
# =====================================================================

print("\n" + "=" * 70)
print("1-TOPSHIRIQ: Chiziqli va Polinomial regressiya modellari")
print("=" * 70)


# --- 1.1 Oddiy chiziqli regressiya ---
print("\n--- 1.1 Oddiy chiziqli regressiya ---")

lin_model = LinearRegression()
lin_model.fit(X_train, y_train)
y_pred_lin = lin_model.predict(X_test)

mse_lin = mean_squared_error(y_test, y_pred_lin)
mae_lin = mean_absolute_error(y_test, y_pred_lin)
r2_lin = r2_score(y_test, y_pred_lin)

print(f"  Koeffitsientlar: {lin_model.coef_.round(4)}")
print(f"  Intercept: {lin_model.intercept_:.4f}")
print(f"  MSE: {mse_lin:.4f}")
print(f"  MAE: {mae_lin:.4f}")
print(f"  R² Score: {r2_lin:.4f}")


# --- 1.2 Polinomial regressiya (turli darajalar) ---
print("\n--- 1.2 Polinomial regressiya (turli darajalar) ---")

print(f"\n{'Daraja':<10} {'MSE (train)':<18} {'MSE (test)':<18} {'R² (test)':<12} {'Xususiyatlar':<15}")
print("-" * 73)

best_degree = 1
best_r2 = -np.inf
best_model = None

for degree in range(1, 6):
    # Polinomial xususiyatlar yaratish
    poly = PolynomialFeatures(degree=degree, include_bias=False)
    X_train_poly = poly.fit_transform(X_train)
    X_test_poly = poly.transform(X_test)
    
    # Normallash
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train_poly)
    X_test_scaled = scaler.transform(X_test_poly)
    
    # Model o'qitish
    model = LinearRegression()
    model.fit(X_train_scaled, y_train)
    
    # Bashorat
    y_pred_train = model.predict(X_train_scaled)
    y_pred_test = model.predict(X_test_scaled)
    
    mse_train = mean_squared_error(y_train, y_pred_train)
    mse_test = mean_squared_error(y_test, y_pred_test)
    r2_test = r2_score(y_test, y_pred_test)
    n_features = X_train_poly.shape[1]
    
    print(f"{degree:<10} {mse_train:<18.4f} {mse_test:<18.4f} {r2_test:<12.4f} {n_features:<15}")
    
    if r2_test > best_r2:
        best_r2 = r2_test
        best_degree = degree
        best_model = model

print(f"\n  Eng yaxshi daraja: {best_degree} (R² = {best_r2:.4f})")


# --- 1.3 Eng yaxshi polinomial model bilan bashorat ---
print(f"\n--- 1.3 {best_degree}-daraja polinomial regressiya natijalari ---")

poly_best = PolynomialFeatures(degree=best_degree, include_bias=False)
X_train_best = poly_best.fit_transform(X_train)
X_test_best = poly_best.transform(X_test)

scaler_best = StandardScaler()
X_train_best_s = scaler_best.fit_transform(X_train_best)
X_test_best_s = scaler_best.transform(X_test_best)

model_best = LinearRegression()
model_best.fit(X_train_best_s, y_train)
y_pred_best = model_best.predict(X_test_best_s)

print(f"\n{'#':<5} {'Haqiqiy':<15} {'Bashorat':<15} {'Farq':<15} {'Xatolik %':<12}")
print("-" * 62)
for i in range(min(10, len(y_test))):
    diff = abs(y_test[i] - y_pred_best[i])
    pct = (diff / abs(y_test[i])) * 100 if y_test[i] != 0 else 0
    print(f"{i+1:<5} {y_test[i]:<15.2f} {y_pred_best[i]:<15.2f} {diff:<15.2f} {pct:<12.2f}")


# =====================================================================
# 2-TOPSHIRIQ: Regulyarizatsiya funksiyalarini qo'llash
# =====================================================================

print("\n\n" + "=" * 70)
print("2-TOPSHIRIQ: Regulyarizatsiya funksiyalari")
print("=" * 70)

# Yuqori darajali polinomial (overfitting xavfi bor)
degree = 4
poly = PolynomialFeatures(degree=degree, include_bias=False)
X_train_poly = poly.fit_transform(X_train)
X_test_poly = poly.transform(X_test)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train_poly)
X_test_scaled = scaler.transform(X_test_poly)


# --- 2.1 Oddiy chiziqli regressiya (regulyarizatsiyasiz) ---
print(f"\n--- 2.1 Regulyarizatsiyasiz (daraja={degree}) ---")

model_no_reg = LinearRegression()
model_no_reg.fit(X_train_scaled, y_train)
y_pred_no_reg = model_no_reg.predict(X_test_scaled)

mse_no_reg = mean_squared_error(y_test, y_pred_no_reg)
r2_no_reg = r2_score(y_test, y_pred_no_reg)
coef_sum_no_reg = np.sum(np.abs(model_no_reg.coef_))

print(f"  MSE: {mse_no_reg:.4f}")
print(f"  R²: {r2_no_reg:.4f}")
print(f"  Koeffitsientlar yig'indisi (|w|): {coef_sum_no_reg:.4f}")


# --- 2.2 Ridge Regulyarizatsiya (L2) ---
print(f"\n--- 2.2 Ridge Regulyarizatsiya (L2) ---")
w_header = "|w| yig'indisi"
print(f"\n{'Alpha':<12} {'MSE (test)':<18} {'R² (test)':<12} {w_header:<18}")
print("-" * 60)

best_ridge_r2 = -np.inf
best_ridge_alpha = 0

for alpha in [0.01, 0.1, 1.0, 10.0, 100.0]:
    ridge = Ridge(alpha=alpha)
    ridge.fit(X_train_scaled, y_train)
    y_pred_ridge = ridge.predict(X_test_scaled)
    
    mse_r = mean_squared_error(y_test, y_pred_ridge)
    r2_r = r2_score(y_test, y_pred_ridge)
    coef_sum = np.sum(np.abs(ridge.coef_))
    
    print(f"{alpha:<12} {mse_r:<18.4f} {r2_r:<12.4f} {coef_sum:<18.4f}")
    
    if r2_r > best_ridge_r2:
        best_ridge_r2 = r2_r
        best_ridge_alpha = alpha

print(f"\n  Eng yaxshi Ridge alpha: {best_ridge_alpha} (R² = {best_ridge_r2:.4f})")


# --- 2.3 Lasso Regulyarizatsiya (L1) ---
print(f"\n--- 2.3 Lasso Regulyarizatsiya (L1) ---")
w_header2 = "|w| yig'indisi"
print(f"\n{'Alpha':<12} {'MSE (test)':<18} {'R² (test)':<12} {w_header2:<18} {'Nol koeff.':<12}")
print("-" * 72)

best_lasso_r2 = -np.inf
best_lasso_alpha = 0

for alpha in [0.01, 0.1, 1.0, 10.0, 100.0]:
    lasso = Lasso(alpha=alpha, max_iter=10000)
    lasso.fit(X_train_scaled, y_train)
    y_pred_lasso = lasso.predict(X_test_scaled)
    
    mse_l = mean_squared_error(y_test, y_pred_lasso)
    r2_l = r2_score(y_test, y_pred_lasso)
    coef_sum = np.sum(np.abs(lasso.coef_))
    zero_coefs = np.sum(lasso.coef_ == 0)
    
    print(f"{alpha:<12} {mse_l:<18.4f} {r2_l:<12.4f} {coef_sum:<18.4f} {zero_coefs:<12}")
    
    if r2_l > best_lasso_r2:
        best_lasso_r2 = r2_l
        best_lasso_alpha = alpha

print(f"\n  Eng yaxshi Lasso alpha: {best_lasso_alpha} (R² = {best_lasso_r2:.4f})")
print(f"  Lasso ortiqcha xususiyatlarni olib tashlab, modelni soddalashtiradi")


# --- 2.4 ElasticNet (L1 + L2) ---
print(f"\n--- 2.4 ElasticNet Regulyarizatsiya (L1 + L2) ---")
print(f"\n{'Alpha':<10} {'L1 ratio':<12} {'MSE':<18} {'R²':<12} {'Nol koeff.':<12}")
print("-" * 64)

for alpha in [0.1, 1.0, 10.0]:
    for l1_ratio in [0.2, 0.5, 0.8]:
        en = ElasticNet(alpha=alpha, l1_ratio=l1_ratio, max_iter=10000)
        en.fit(X_train_scaled, y_train)
        y_pred_en = en.predict(X_test_scaled)
        
        mse_en = mean_squared_error(y_test, y_pred_en)
        r2_en = r2_score(y_test, y_pred_en)
        zero_coefs = np.sum(en.coef_ == 0)
        
        print(f"{alpha:<10} {l1_ratio:<12} {mse_en:<18.4f} {r2_en:<12.4f} {zero_coefs:<12}")


# --- 2.5 Barcha modellarni solishtirish ---
print(f"\n\n--- 2.5 Barcha modellarni yakuniy solishtirish ---")

# Eng yaxshi modellar
models = {
    "Chiziqli regressiya": LinearRegression(),
    f"Polinomial (daraja={best_degree})": None,  # alohida
    f"Ridge (alpha={best_ridge_alpha})": Ridge(alpha=best_ridge_alpha),
    f"Lasso (alpha={best_lasso_alpha})": Lasso(alpha=best_lasso_alpha, max_iter=10000),
    "ElasticNet (a=0.1, l1=0.5)": ElasticNet(alpha=0.1, l1_ratio=0.5, max_iter=10000)
}

print(f"\n{'Model':<35} {'MSE':<18} {'MAE':<15} {'R²':<12}")
print("-" * 80)

# Chiziqli
lin = LinearRegression()
lin.fit(X_train, y_train)
y_p = lin.predict(X_test)
print(f"{'Chiziqli regressiya':<35} {mean_squared_error(y_test, y_p):<18.4f} {mean_absolute_error(y_test, y_p):<15.4f} {r2_score(y_test, y_p):<12.4f}")

# Polinomial
poly = PolynomialFeatures(degree=best_degree, include_bias=False)
Xtr_p = poly.fit_transform(X_train)
Xte_p = poly.transform(X_test)
sc = StandardScaler()
Xtr_ps = sc.fit_transform(Xtr_p)
Xte_ps = sc.transform(Xte_p)
m = LinearRegression()
m.fit(Xtr_ps, y_train)
y_p = m.predict(Xte_ps)
print(f"{f'Polinomial (daraja={best_degree})':<35} {mean_squared_error(y_test, y_p):<18.4f} {mean_absolute_error(y_test, y_p):<15.4f} {r2_score(y_test, y_p):<12.4f}")

# Regulyarizatsiya modellari
for name, model in [
    (f"Ridge (alpha={best_ridge_alpha})", Ridge(alpha=best_ridge_alpha)),
    (f"Lasso (alpha={best_lasso_alpha})", Lasso(alpha=best_lasso_alpha, max_iter=10000)),
    ("ElasticNet (a=0.1, l1=0.5)", ElasticNet(alpha=0.1, l1_ratio=0.5, max_iter=10000))
]:
    model.fit(X_train_scaled, y_train)
    y_p = model.predict(X_test_scaled)
    print(f"{name:<35} {mean_squared_error(y_test, y_p):<18.4f} {mean_absolute_error(y_test, y_p):<15.4f} {r2_score(y_test, y_p):<12.4f}")


print("\n" + "=" * 70)
print("XULOSA:")
print("- Chiziqli regressiya oddiy, lekin nochiziqli ma'lumotlarga mos kelmaydi")
print("- Polinomial regressiya nochiziqli munosabatlarni yaxshi modellaydi")
print("- Ridge (L2) koeffitsientlarni kichiklashtiradi, ortiqcha moslashuvni kamaytiradi")
print("- Lasso (L1) keraksiz xususiyatlarni olib tashlab, modelni soddalashtiradi")
print("- ElasticNet Ridge va Lasso afzalliklarini birlashtiradi")
print("=" * 70)
