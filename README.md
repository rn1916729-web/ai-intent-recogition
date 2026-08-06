# Intent Classifier

This project is a machine learning-based intent classification system that identifies the intent behind a user's text. It uses Natural Language Processing (NLP) techniques to preprocess text and a classification model to predict the correct intent.

## Features

- Text preprocessing
- Intent prediction
- TF-IDF feature extraction
- Model training and evaluation
- FastAPI integration
- MLflow experiment tracking
- Docker support
- Kubernetes deployment

## Technologies

- Python
- Scikit-learn
- Pandas
- FastAPI
- MLflow
- Docker
- Kubernetes

## Project Structure

```
intent-classifier/
├── app/
├── data/
├── model/
├── src/
├── train.py
├── app.py
├── requirements.txt
└── README.md
```

## Getting Started

```bash
pip install -r requirements.txt
python train.py
python app.py
```

## Example

**Input**

```
Book a flight to Delhi
```

**Output**

```
Intent: book_flight
```

## Purpose

The purpose of this project is to build an end-to-end intent classification system while learning machine learning, NLP, and MLOps concepts such as model training, experiment tracking, API development, and deployment.
for running these model 
PS C:\Users\Raj Nandini> curl.exe -X POST "http://127.0.0.1:5000/predict" `
>> -H "Content-Type: application/json" `
>> -d "{\"text\":\"hello\"}"
<!doctype html>
<html lang=en>
<title>400 Bad Request</title>
<h1>Bad Request</h1>
<p>Failed to decode JSON object: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)</p>
curl: (3) URL rejected: Port number was not a decimal number between 0 and 65535
PS C:\Users\Raj Nandini> $body = @{
>>     text = "hello"
>> } | ConvertTo-Json
PS C:\Users\Raj Nandini>
PS C:\Users\Raj Nandini> Invoke-RestMethod -Uri "http://127.0.0.1:5000/predict" `
>>     -Method POST `
>>     -ContentType "application/json" `
>>     -Body $body