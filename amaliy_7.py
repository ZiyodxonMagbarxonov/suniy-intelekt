"""
Amaliy mashg'ulot - 7
Mavzu: Mashinali o'qitish. Mashinali o'qitish turlari.
       Ma'lumotlarni normallashtrish. Xatoliklarni hisoblash.
       Gradiyent pastlash algoritmlari.

Topshiriqlar:
1. Ixtiyoriy mashinali o'qitish masalasiga misol keltiring va masalasini tahlil qiling.
"""

import numpy as np
import warnings
warnings.filterwarnings('ignore')

# =====================================================================
# 1-TOPSHIRIQ: Uy narxini bashorat qilish - Mashinali o'qitish misoli
# =====================================================================

print("=" * 70)
print("MASHINALI O'QITISH: Uy narxini bashorat qilish")
print("=" * 70)


# --- 1.1 Ma'lumotlarni yaratish ---
print("\n--- 1.1 Ma'lumotlarni yaratish ---")

np.random.seed(42)
n_samples = 100

# Xususiyatlar
maydoni = np.random.uniform(30, 200, n_samples)          # kv.m
xonalar_soni = np.random.randint(1, 6, n_samples)         # xonalar
qavat = np.random.randint(1, 16, n_samples)               # qavat
shahar_markaz_km = np.random.uniform(1, 30, n_samples)     # markaz masofa

# Narx (formula + shovqin)
narx = (maydoni * 500 + xonalar_soni * 10000 + 
        qavat * 1000 - shahar_markaz_km * 800 + 
        np.random.normal(0, 5000, n_samples))

# Ma'lumotlarni DataFrame ga o'xshash tarzda saqlash
X = np.column_stack([maydoni, xonalar_soni, qavat, shahar_markaz_km])
y = narx

print(f"Jami namunalar soni: {n_samples}")
print(f"Xususiyatlar soni: {X.shape[1]}")
print(f"Xususiyatlar: Maydon(kv.m), Xonalar soni, Qavat, Markaz masofa(km)")
print(f"\nBirinchi 5 ta namuna:")
print(f"{'Maydon':<10} {'Xonalar':<10} {'Qavat':<8} {'Masofa':<10} {'Narx($)':<12}")
print("-" * 50)
for i in range(5):
    print(f"{X[i,0]:<10.1f} {X[i,1]:<10.0f} {X[i,2]:<8.0f} {X[i,3]:<10.1f} {y[i]:<12.0f}")


# --- 1.2 Ma'lumotlarni normallash ---
print("\n\n--- 1.2 Ma'lumotlarni normallash (StandardScaler) ---")

class StandardScaler:
    """Ma'lumotlarni normallashtirish: (x - mean) / std"""
    
    def fit(self, X):
        self.mean = np.mean(X, axis=0)
        self.std = np.std(X, axis=0)
        return self
    
    def transform(self, X):
        return (X - self.mean) / self.std
    
    def fit_transform(self, X):
        self.fit(X)
        return self.transform(X)

class MinMaxScaler:
    """Ma'lumotlarni 0-1 oralig'iga keltirish"""
    
    def fit(self, X):
        self.min = np.min(X, axis=0)
        self.max = np.max(X, axis=0)
        return self
    
    def transform(self, X):
        return (X - self.min) / (self.max - self.min)
    
    def fit_transform(self, X):
        self.fit(X)
        return self.transform(X)

# Normallash
std_scaler = StandardScaler()
X_std = std_scaler.fit_transform(X)

mm_scaler = MinMaxScaler()
X_mm = mm_scaler.fit_transform(X)

print(f"Asl ma'lumotlar (birinchi namuna):   {X[0]}")
print(f"StandardScaler natijasi:             {X_std[0].round(4)}")
print(f"MinMaxScaler natijasi:               {X_mm[0].round(4)}")

print(f"\nStandard Scaler statistikasi:")
print(f"  O'rtacha (mean): {std_scaler.mean.round(2)}")
print(f"  Standart og'ish: {std_scaler.std.round(2)}")


# --- 1.3 Ma'lumotlarni bo'lish (Train/Test split) ---
print("\n\n--- 1.3 Ma'lumotlarni o'qitish va testga bo'lish ---")

def train_test_split(X, y, test_size=0.2, random_state=42):
    np.random.seed(random_state)
    indices = np.random.permutation(len(X))
    test_count = int(len(X) * test_size)
    test_idx = indices[:test_count]
    train_idx = indices[test_count:]
    return X[train_idx], X[test_idx], y[train_idx], y[test_idx]

X_train, X_test, y_train, y_test = train_test_split(X_std, y, test_size=0.2)

print(f"O'qitish to'plami: {X_train.shape[0]} ta namuna")
print(f"Test to'plami: {X_test.shape[0]} ta namuna")


# --- 1.4 Chiziqli regressiya modeli (Gradient Descent bilan) ---
print("\n\n--- 1.4 Gradiyent pastlash bilan chiziqli regressiya ---")

class LinearRegressionGD:
    """Gradiyent pastlash yordamida chiziqli regressiya"""
    
    def __init__(self, learning_rate=0.01, n_iterations=1000):
        self.lr = learning_rate
        self.n_iter = n_iterations
        self.weights = None
        self.bias = None
        self.loss_history = []
    
    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0
        
        for i in range(self.n_iter):
            # Bashorat
            y_pred = np.dot(X, self.weights) + self.bias
            
            # Xatolik (MSE)
            loss = np.mean((y_pred - y) ** 2)
            self.loss_history.append(loss)
            
            # Gradiyentlarni hisoblash
            dw = (2 / n_samples) * np.dot(X.T, (y_pred - y))
            db = (2 / n_samples) * np.sum(y_pred - y)
            
            # Vaznlarni yangilash
            self.weights -= self.lr * dw
            self.bias -= self.lr * db
        
        return self
    
    def predict(self, X):
        return np.dot(X, self.weights) + self.bias

# Modelni yaratish va o'qitish
model = LinearRegressionGD(learning_rate=0.01, n_iterations=1000)
model.fit(X_train, y_train)

print(f"Vaznlar (weights): {model.weights.round(2)}")
print(f"Bias: {model.bias:.2f}")
print(f"\nBoshlang'ich xatolik: {model.loss_history[0]:,.0f}")
print(f"Yakuniy xatolik: {model.loss_history[-1]:,.0f}")

# Bashorat qilish
y_pred = model.predict(X_test)


# --- 1.5 Xatoliklarni hisoblash ---
print("\n\n--- 1.5 Xatoliklarni hisoblash ---")

def mean_squared_error(y_true, y_pred):
    """O'rtacha kvadratik xatolik (MSE)"""
    return np.mean((y_true - y_pred) ** 2)

def mean_absolute_error(y_true, y_pred):
    """O'rtacha absolyut xatolik (MAE)"""
    return np.mean(np.abs(y_true - y_pred))

def root_mean_squared_error(y_true, y_pred):
    """O'rtacha kvadratik xatolikning ildizi (RMSE)"""
    return np.sqrt(mean_squared_error(y_true, y_pred))

def r2_score(y_true, y_pred):
    """R-kvadrat koeffitsient (R²)"""
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    return 1 - (ss_res / ss_tot)

mse = mean_squared_error(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
rmse = root_mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"{'Metrika':<40} {'Qiymat':<15}")
print("-" * 55)
print(f"{'Mean Squared Error (MSE)':<40} {mse:,.2f}")
print(f"{'Mean Absolute Error (MAE)':<40} {mae:,.2f}")
print(f"{'Root Mean Squared Error (RMSE)':<40} {rmse:,.2f}")
print(f"{'R² Score':<40} {r2:.4f}")


# --- 1.6 Turli gradiyent pastlash algoritmlari solishtirish ---
print("\n\n--- 1.6 Gradiyent pastlash algoritmlari solishtirish ---")

class SGD(LinearRegressionGD):
    """Stochastic Gradient Descent"""
    
    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0
        self.loss_history = []
        
        for i in range(self.n_iter):
            # Tasodifiy namuna tanlash
            idx = np.random.randint(0, n_samples)
            xi = X[idx:idx+1]
            yi = y[idx:idx+1]
            
            y_pred = np.dot(xi, self.weights) + self.bias
            
            dw = 2 * np.dot(xi.T, (y_pred - yi)).flatten()
            db = 2 * np.sum(y_pred - yi)
            
            self.weights -= self.lr * dw
            self.bias -= self.lr * db
            
            # Barcha namunalar uchun xatolik
            if i % 100 == 0:
                full_pred = np.dot(X, self.weights) + self.bias
                loss = np.mean((full_pred - y) ** 2)
                self.loss_history.append(loss)
        
        return self

class MiniBatchGD(LinearRegressionGD):
    """Mini-Batch Gradient Descent"""
    
    def __init__(self, learning_rate=0.01, n_iterations=1000, batch_size=16):
        super().__init__(learning_rate, n_iterations)
        self.batch_size = batch_size
    
    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0
        self.loss_history = []
        
        for i in range(self.n_iter):
            indices = np.random.choice(n_samples, self.batch_size, replace=False)
            X_batch = X[indices]
            y_batch = y[indices]
            
            y_pred = np.dot(X_batch, self.weights) + self.bias
            
            dw = (2 / self.batch_size) * np.dot(X_batch.T, (y_pred - y_batch))
            db = (2 / self.batch_size) * np.sum(y_pred - y_batch)
            
            self.weights -= self.lr * dw
            self.bias -= self.lr * db
            
            if i % 100 == 0:
                full_pred = np.dot(X, self.weights) + self.bias
                loss = np.mean((full_pred - y) ** 2)
                self.loss_history.append(loss)
        
        return self

# Modellarni o'qitish
model_bgd = LinearRegressionGD(learning_rate=0.01, n_iterations=1000)
model_bgd.fit(X_train, y_train)
pred_bgd = model_bgd.predict(X_test)

model_sgd = SGD(learning_rate=0.001, n_iterations=1000)
model_sgd.fit(X_train, y_train)
pred_sgd = model_sgd.predict(X_test)

model_mbgd = MiniBatchGD(learning_rate=0.01, n_iterations=1000, batch_size=16)
model_mbgd.fit(X_train, y_train)
pred_mbgd = model_mbgd.predict(X_test)

print(f"{'Algoritm':<30} {'MSE':<18} {'MAE':<15} {'R²':<10}")
print("-" * 73)

for name, pred in [("Batch GD", pred_bgd), ("Stochastic GD", pred_sgd), ("Mini-Batch GD", pred_mbgd)]:
    mse_val = mean_squared_error(y_test, pred)
    mae_val = mean_absolute_error(y_test, pred)
    r2_val = r2_score(y_test, pred)
    print(f"{name:<30} {mse_val:<18,.0f} {mae_val:<15,.0f} {r2_val:<10.4f}")


# --- 1.7 Bashorat natijalari ---
print("\n\n--- 1.7 Test natijalarini solishtirish (Batch GD) ---")
print(f"{'#':<5} {'Haqiqiy narx($)':<18} {'Bashorat($)':<18} {'Farq($)':<15}")
print("-" * 56)
for i in range(min(10, len(y_test))):
    diff = abs(y_test[i] - pred_bgd[i])
    print(f"{i+1:<5} {y_test[i]:<18,.0f} {pred_bgd[i]:<18,.0f} {diff:<15,.0f}")


print("\n" + "=" * 70)
print("XULOSA:")
print("- Uy narxini bashorat qilish mashinali o'qitish modeli yaratildi")
print("- Ma'lumotlar StandardScaler va MinMaxScaler bilan normallashtirildi")
print("- MSE, MAE, RMSE, R² xatolik metrikalari hisoblab chiqildi")
print("- Batch GD, SGD va Mini-Batch GD algoritmlari solishtirildi")
print("- Gradiyent pastlash jarayonida xatolik kamayishi kuzatildi")
print("=" * 70)
