# modeling_evaluation.py
# modeling_evaluation.py
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error

def get_models():
    return {
        'LinearRegression': LinearRegression(),
        'RandomForestRegressor': RandomForestRegressor(random_state=42),
        'DecisionTreeRegressor': DecisionTreeRegressor(random_state=42)
    }

def model_evaluation(model, x_test, y_test, modelname):
    pred = model.predict(x_test)
    mae = mean_absolute_error(y_test, pred)
    rmse = root_mean_squared_error(y_test, pred)
    r2 = r2_score(y_test, pred) * 100

    print(f"\n{modelname} performance:")
    print(f"MAE : {mae:.2f}")
    print(f"RMSE : {rmse:.2f}")
    print(f"R2 Score : {r2:.2f}")
    return r2