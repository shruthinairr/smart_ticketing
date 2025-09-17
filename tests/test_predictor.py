# tests/test_predictor.py
from ModelPredict.predictor import predict_incident



def test_predict_incident_returns_dict():
    result = predict_incident("VPN issue", "User cannot connect to VPN")
    assert isinstance(result, dict)
    assert "Predicted_CI" in result
    assert "CI_Confidence" in result
    assert "Predicted_Category" in result
    assert "Category_Confidence" in result
