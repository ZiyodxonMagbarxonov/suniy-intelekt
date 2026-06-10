"""
Amaliy mashg'ulot - 9
Mavzu: Mashinali o'qitishda sinflashtirish algoritmlari.
       K-NN, Logistik regressiya, SVM, Random Forest, Decision Tree.

Topshiriqlar:
1. K-NN algoritmi asosida yechish. Logistik regressiya. Support vektor mashinasi (SVM).
   Random forest. Decision tree. Misollar keltiring va tahlil qiling.
"""

import numpy as np
from sklearn.datasets import load_iris, load_wine
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (accuracy_score, classification_report, 
                              confusion_matrix, precision_score, 
                              recall_score, f1_score)
import warnings
warnings.filterwarnings('ignore')


# =====================================================================
# Ma'lumotlarni yuklash va tayyorlash
# =====================================================================

print("=" * 70)
print("AMALIY 9: Sinflashtirish algoritmlari")
print("=" * 70)

# Iris datasetini yuklash
iris = load_iris()
X_iris = iris.data
y_iris = iris.target
iris_names = iris.target_names

# Wine datasetini yuklash (qo'shimcha misol)
wine = load_wine()
X_wine = wine.data
y_wine = wine.target
wine_names = wine.target_names

print(f"\n--- Ma'lumotlar ---")
print(f"\n1. Iris dataseti:")
print(f"   Namunalar: {X_iris.shape[0]}, Xususiyatlar: {X_iris.shape[1]}")
print(f"   Sinflar: {list(iris_names)}")
print(f"   Xususiyatlar: {iris.feature_names}")

print(f"\n2. Wine dataseti:")
print(f"   Namunalar: {X_wine.shape[0]}, Xususiyatlar: {X_wine.shape[1]}")
print(f"   Sinflar: {list(wine_names)}")

# Ma'lumotlarni bo'lish
X_train_i, X_test_i, y_train_i, y_test_i = train_test_split(
    X_iris, y_iris, test_size=0.3, random_state=42
)
X_train_w, X_test_w, y_train_w, y_test_w = train_test_split(
    X_wine, y_wine, test_size=0.3, random_state=42
)

# Normallash
scaler_i = StandardScaler()
X_train_i_s = scaler_i.fit_transform(X_train_i)
X_test_i_s = scaler_i.transform(X_test_i)

scaler_w = StandardScaler()
X_train_w_s = scaler_w.fit_transform(X_train_w)
X_test_w_s = scaler_w.transform(X_test_w)


# =====================================================================
# 1. K-NN (K-Nearest Neighbors) Algoritmi
# =====================================================================

print("\n\n" + "=" * 70)
print("1. K-NN (K-Nearest Neighbors) ALGORITMI")
print("=" * 70)

# Turli K qiymatlari bilan sinash
print("\n--- Turli K qiymatlari bilan Iris datasetida sinash ---")
cv_header = "Cross-val o'rtacha"
print(f"{'K':<8} {'Aniqlik (test)':<18} {cv_header:<20}")
print("-" * 46)

best_k = 1
best_acc = 0

for k in [1, 3, 5, 7, 9, 11]:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train_i_s, y_train_i)
    y_pred = knn.predict(X_test_i_s)
    acc = accuracy_score(y_test_i, y_pred)
    cv_scores = cross_val_score(knn, X_iris, y_iris, cv=5)
    
    print(f"{k:<8} {acc:<18.4f} {cv_scores.mean():<20.4f}")
    
    if acc > best_acc:
        best_acc = acc
        best_k = k

print(f"\n  Eng yaxshi K: {best_k} (Aniqlik: {best_acc:.4f})")

# Eng yaxshi K bilan batafsil natijalar
knn_best = KNeighborsClassifier(n_neighbors=best_k)
knn_best.fit(X_train_i_s, y_train_i)
y_pred_knn = knn_best.predict(X_test_i_s)

print(f"\n  Classification Report (K={best_k}):")
print(classification_report(y_test_i, y_pred_knn, target_names=iris_names))

print(f"  Confusion Matrix:")
cm = confusion_matrix(y_test_i, y_pred_knn)
print(f"  {cm}")


# =====================================================================
# 2. Logistik Regressiya
# =====================================================================

print("\n\n" + "=" * 70)
print("2. LOGISTIK REGRESSIYA")
print("=" * 70)

# Turli parametrlar bilan
print("\n--- Turli C qiymatlari bilan sinash ---")
print(f"{'C':<12} {'Solver':<15} {'Aniqlik':<12}")
print("-" * 39)

for C in [0.01, 0.1, 1.0, 10.0, 100.0]:
    log_reg = LogisticRegression(C=C, max_iter=200, solver='lbfgs')
    log_reg.fit(X_train_i_s, y_train_i)
    y_pred = log_reg.predict(X_test_i_s)
    acc = accuracy_score(y_test_i, y_pred)
    print(f"{C:<12} {'lbfgs':<15} {acc:<12.4f}")

# Eng yaxshi model
log_reg_best = LogisticRegression(C=1.0, max_iter=200, solver='lbfgs')
log_reg_best.fit(X_train_i_s, y_train_i)
y_pred_log = log_reg_best.predict(X_test_i_s)

print(f"\n  Classification Report (C=1.0):")
print(classification_report(y_test_i, y_pred_log, target_names=iris_names))

# Ehtimolliklar
y_proba = log_reg_best.predict_proba(X_test_i_s)
print(f"  Birinchi 5 ta namuna ehtimolliklari:")
print(f"  {'#':<5} {'Setosa':<12} {'Versicolor':<14} {'Virginica':<12} {'Bashorat':<12}")
print(f"  {'-'*55}")
for i in range(5):
    pred_name = iris_names[y_pred_log[i]]
    print(f"  {i+1:<5} {y_proba[i][0]:<12.4f} {y_proba[i][1]:<14.4f} {y_proba[i][2]:<12.4f} {pred_name:<12}")


# =====================================================================
# 3. Support Vektor Mashinasi (SVM)
# =====================================================================

print("\n\n" + "=" * 70)
print("3. SUPPORT VEKTOR MASHINASI (SVM)")
print("=" * 70)

# Turli kernel funktsiyalari
print("\n--- Turli kernel funktsiyalari bilan sinash ---")
print(f"{'Kernel':<15} {'C':<8} {'Aniqlik':<12} {'Cross-val':<12}")
print("-" * 47)

for kernel in ['linear', 'rbf', 'poly', 'sigmoid']:
    for C in [0.1, 1.0, 10.0]:
        svm = SVC(kernel=kernel, C=C, gamma='scale')
        svm.fit(X_train_i_s, y_train_i)
        y_pred = svm.predict(X_test_i_s)
        acc = accuracy_score(y_test_i, y_pred)
        cv_scores = cross_val_score(svm, X_iris, y_iris, cv=5)
        print(f"{kernel:<15} {C:<8} {acc:<12.4f} {cv_scores.mean():<12.4f}")

# Eng yaxshi SVM
svm_best = SVC(kernel='rbf', C=1.0, gamma='scale')
svm_best.fit(X_train_i_s, y_train_i)
y_pred_svm = svm_best.predict(X_test_i_s)

print(f"\n  Classification Report (kernel=rbf, C=1.0):")
print(classification_report(y_test_i, y_pred_svm, target_names=iris_names))


# =====================================================================
# 4. Random Forest
# =====================================================================

print("\n\n" + "=" * 70)
print("4. RANDOM FOREST")
print("=" * 70)

# Turli parametrlar
print("\n--- Turli daraxt sonlari bilan sinash ---")
print(f"{'Daraxtlar':<12} {'Max chuqurlik':<16} {'Aniqlik':<12} {'Cross-val':<12}")
print("-" * 52)

for n_trees in [10, 50, 100, 200]:
    for depth in [3, 5, None]:
        rf = RandomForestClassifier(n_estimators=n_trees, max_depth=depth, random_state=42)
        rf.fit(X_train_i_s, y_train_i)
        y_pred = rf.predict(X_test_i_s)
        acc = accuracy_score(y_test_i, y_pred)
        cv_scores = cross_val_score(rf, X_iris, y_iris, cv=5)
        depth_str = str(depth) if depth else "None"
        print(f"{n_trees:<12} {depth_str:<16} {acc:<12.4f} {cv_scores.mean():<12.4f}")

# Eng yaxshi Random Forest
rf_best = RandomForestClassifier(n_estimators=100, max_depth=None, random_state=42)
rf_best.fit(X_train_i_s, y_train_i)
y_pred_rf = rf_best.predict(X_test_i_s)

print(f"\n  Classification Report (n_trees=100):")
print(classification_report(y_test_i, y_pred_rf, target_names=iris_names))

# Xususiyatlar ahamiyati
print(f"  Xususiyatlar ahamiyati (Feature Importance):")
for name, imp in sorted(zip(iris.feature_names, rf_best.feature_importances_), key=lambda x: -x[1]):
    bar = "#" * int(imp * 40)
    print(f"    {name:<25} {imp:.4f} {bar}")


# =====================================================================
# 5. Decision Tree (Qaror Daraxti)
# =====================================================================

print("\n\n" + "=" * 70)
print("5. DECISION TREE (QAROR DARAXTI)")
print("=" * 70)

# Turli chuqurliklar bilan
print("\n--- Turli chuqurliklar bilan sinash ---")
print(f"{'Chuqurlik':<12} {'Criterion':<15} {'Aniqlik':<12} {'Cross-val':<12}")
print("-" * 51)

for depth in [2, 3, 5, 7, None]:
    for criterion in ['gini', 'entropy']:
        dt = DecisionTreeClassifier(max_depth=depth, criterion=criterion, random_state=42)
        dt.fit(X_train_i_s, y_train_i)
        y_pred = dt.predict(X_test_i_s)
        acc = accuracy_score(y_test_i, y_pred)
        cv_scores = cross_val_score(dt, X_iris, y_iris, cv=5)
        depth_str = str(depth) if depth else "None"
        print(f"{depth_str:<12} {criterion:<15} {acc:<12.4f} {cv_scores.mean():<12.4f}")

# Eng yaxshi Decision Tree
dt_best = DecisionTreeClassifier(max_depth=5, criterion='gini', random_state=42)
dt_best.fit(X_train_i_s, y_train_i)
y_pred_dt = dt_best.predict(X_test_i_s)

print(f"\n  Classification Report (depth=5, gini):")
print(classification_report(y_test_i, y_pred_dt, target_names=iris_names))

# Qaror daraxti tuzilmasi
print(f"  Qaror daraxti xususiyatlari:")
print(f"    Barcha tugunlar: {dt_best.tree_.node_count}")
print(f"    Chuqurlik: {dt_best.get_depth()}")
print(f"    Barglari: {dt_best.get_n_leaves()}")


# =====================================================================
# YAKUNIY SOLISHTIRISH
# =====================================================================

print("\n\n" + "=" * 70)
print("BARCHA ALGORITMLARNI SOLISHTIRISH (Iris dataseti)")
print("=" * 70)

results = {
    f"K-NN (K={best_k})": y_pred_knn,
    "Logistik regressiya": y_pred_log,
    "SVM (RBF)": y_pred_svm,
    "Random Forest": y_pred_rf,
    "Decision Tree": y_pred_dt
}

print(f"\n{'Algoritm':<25} {'Accuracy':<12} {'Precision':<12} {'Recall':<12} {'F1-Score':<12}")
print("-" * 73)

for name, y_pred in results.items():
    acc = accuracy_score(y_test_i, y_pred)
    prec = precision_score(y_test_i, y_pred, average='weighted')
    rec = recall_score(y_test_i, y_pred, average='weighted')
    f1 = f1_score(y_test_i, y_pred, average='weighted')
    print(f"{name:<25} {acc:<12.4f} {prec:<12.4f} {rec:<12.4f} {f1:<12.4f}")


# Wine dataseti bilan ham tekshirish
print(f"\n\n--- Wine dataseti bilan solishtirish ---")
print(f"\n{'Algoritm':<25} {'Accuracy':<12} {'F1-Score':<12}")
print("-" * 49)

wine_models = [
    (f"K-NN (K=5)", KNeighborsClassifier(n_neighbors=5)),
    ("Logistik regressiya", LogisticRegression(C=1.0, max_iter=200)),
    ("SVM (RBF)", SVC(kernel='rbf', C=1.0)),
    ("Random Forest", RandomForestClassifier(n_estimators=100, random_state=42)),
    ("Decision Tree", DecisionTreeClassifier(max_depth=5, random_state=42))
]

for name, model in wine_models:
    model.fit(X_train_w_s, y_train_w)
    y_pred = model.predict(X_test_w_s)
    acc = accuracy_score(y_test_w, y_pred)
    f1 = f1_score(y_test_w, y_pred, average='weighted')
    print(f"{name:<25} {acc:<12.4f} {f1:<12.4f}")


print("\n" + "=" * 70)
print("XULOSA:")
print("- K-NN: Oddiy va samarali, K qiymatini tanlash muhim")
print("- Logistik regressiya: Ehtimollik asosida ishlaydi, tushuntirish oson")
print("- SVM: Yuqori aniqlik, kernel tanlash muhim")
print("- Random Forest: Eng barqaror va overfittingga chidamli")
print("- Decision Tree: Vizual va tushunarli, lekin overfitting xavfi bor")
print("- Iris va Wine datasetlarida barcha algoritmlar taqqoslandi")
print("=" * 70)
