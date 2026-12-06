# train.py - FINAL FIXED VERSION - Paste full file
import pickle
from sklearn.model_selection import train_test_split
from freight_cost_prediction.data_processing import load_and_clean
from freight_cost_prediction.modeling_evaluation import get_models
from freight_cost_prediction.modeling_evaluation import model_evaluation
# 1. Load
X, Y, data = load_and_clean()

# 2. Split
x_train, x_test, y_train, y_test = train_test_split(X, Y, test_size=0.2, random_state=42)

# 3. Train All 3 + Auto Pick Best
best_score = 0
best_model = None
best_name = ""

for name, model in get_models().items():
    model.fit(x_train, y_train)
    score = model_evaluation(model, x_test, y_test, name)
    if score > best_score:
        best_score = score
        best_model = model
        best_name = name

print(f"\nWINNER: {best_name} with {best_score:.2f}% R2")

# 4. SAVE
with open("models/best_freight_model.pkl", "wb") as f:
    pickle.dump(best_model, f)

print("Saved to models/best_freight_model.pkl")

