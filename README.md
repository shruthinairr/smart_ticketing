# Incident Prediction

This repo provides a simple Python-based  prediction system.  
It loads pre-trained ML models (`.pkl` files) to classify incident CIs and category :

- **Configuration Items (CI)**
- **Categories**

## 1. Clone the repo
```bash
git clone https://github.com/shruthinairr/smart_ticketing.git
cd smart_ticketing
```
## 2. Create and activate virtual environment (using pyenv)
```bash
pyenv virtualenv 3.11.13 incident-predict
pyenv activate incident-predict
```
## 3. Install dependencies
```bash
pip install -r requirements.txt
```

## 4.Run manually
```bash
python -m ModelPredict.run_predictor
You’ll be asked for a title and description, and predictions will be printed as JSON
```

## 5.Function testing
Run tests with pytest
```bash
pytest
```

## 6.Dependencies
See requirements.txt for exact versions.
Key libraries:
scikit-learn
numpy
joblib
pytest

Models were trained on scikit-learn 1.7.1.
If you see warnings in newer versions (e.g., 1.7.2), pin the version in requirements.txt:

