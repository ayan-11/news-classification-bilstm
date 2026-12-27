# News Classification System using BiLSTM

A deep learning-based NLP application that automatically classifies news articles into four categories using a Bidirectional Long Short-Term Memory (BiLSTM) network built with PyTorch.

The trained model is integrated with a Flask web application and packaged using Docker.

## Project Overview

The system predicts the category of a news article:

- World
- Sports
- Business
- Sci/Tech

It also displays the prediction confidence and probability distribution across all four categories.

## Dataset

- Dataset: AG News
- Source: Hugging Face – fancyzhx/ag_news
- Training samples: 120,000
- Testing samples: 7,600
- Number of classes: 4

## Model Architecture

The project uses a Bidirectional LSTM neural network.

Architecture:

1. Tokenization and text preprocessing
2. Vocabulary creation (30,000 tokens)
3. Embedding layer (128 dimensions)
4. Bidirectional LSTM (128 hidden dimensions per direction)
5. Dropout (0.3)
6. Fully connected output layer
7. Softmax for class probabilities

## Model Performance

Final BiLSTM test results:

| Metric             |  Score |
| ------------------ | -----: |
| Accuracy           | 91.28% |
| Weighted Precision | 91.29% |
| Weighted Recall    | 91.28% |
| Weighted F1-score  | 91.28% |
| Test Loss          | 0.2588 |

## Technology Stack

- Python 3.11
- PyTorch
- NumPy
- Flask
- HTML
- CSS
- JavaScript
- Docker
- Gunicorn

## Project Structure

```text
News_Classification/
│
├── artifacts/
│   └── news_bilstm_model.pth
│
├── app/
│   ├── __init__.py
│   ├── app.py
│   ├── model.py
│   ├── preprocessing.py
│   ├── templates/
│   └── static/
│
├── tests/
│   └── test_prediction.py
│
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Run Locally

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/news-classification-bilstm.git
cd news-classification-bilstm
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the Flask application:

```bash
python -m app.app
```

Open:

http://localhost:5000/

## Run Using Docker

Build the Docker image:

```bash
docker build -t news-classification .
```

Run the container:

```bash
docker run -d -p 5000:5000 --name news-classifier-container news-classification
```

Open:

http://localhost:5000/

Health check:

http://localhost:5000/health

## API Endpoint

### POST /predict

Request:

```json
{
  "article": "Apple announces a new artificial intelligence chip designed to improve the performance of its latest devices."
}
```

The API returns:

- Predicted category
- Prediction confidence
- Probability distribution across all categories

### GET /health

Checks application and model availability.

## Key Features

- Automated news article classification
- Bidirectional sequence learning
- Four-category prediction
- Confidence score and probability distribution
- Flask-based interactive dashboard
- REST API for predictions
- Docker containerization
- Production WSGI server using Gunicorn

## Future Improvements

- Experiment with attention-based architectures.
- Evaluate transformer-based models such as BERT.
- Deploy the application to a cloud platform.

## Author

Ayan Mukherjee

GitHub: https://github.com/YOUR_USERNAME
