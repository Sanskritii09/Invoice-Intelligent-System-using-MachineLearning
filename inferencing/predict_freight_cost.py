# predict_freight_cost.py
import pickle

model = pickle.load(open("models/best_freight_model.pkl", "rb"))

def predict(quantity, dollars):
    return model.predict([[quantity, dollars]])[0]