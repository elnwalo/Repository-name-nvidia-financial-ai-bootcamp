import mlflow
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from mlflow.models import infer_signature

X, y = load_iris(return_X_y=True)

with mlflow.start_run():
    model = RandomForestClassifier()
    model.fit(X, y)
    accuracy = model.score(X, y)
    mlflow.log_metric("accuracy", accuracy)

    # Infer signature from training data + predictions
    signature = infer_signature(X, model.predict(X))

    mlflow.sklearn.log_model(
        model,
        name="iris-model",           # replaces artifact_path
        signature=signature,          # fixes warning #2
        input_example=X[:5]           # fixes warning #2
    )

print("Run completed.")
