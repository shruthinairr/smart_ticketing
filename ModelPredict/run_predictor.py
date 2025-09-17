# ModelPredict/run_predictor.py
from ModelPredict.predictor import predict_incident

if __name__ == "__main__":
    title = input("Enter title: ")
    description = input("Enter description: ")

    result = predict_incident(title, description)
    print("\nPrediction Result:")
    print(result)
