
import torch
import torch.nn as nn
import os

from app.preprocessing import clean_text, encode_and_pad


class NewsBiLSTM(nn.Module):

    def __init__(
        self,
        vocab_size,
        embedding_dim,
        hidden_dim,
        output_dim,
        dropout
    ):

        super(NewsBiLSTM, self).__init__()

        self.embedding = nn.Embedding(
            vocab_size,
            embedding_dim,
            padding_idx=0
        )

        self.lstm = nn.LSTM(
            input_size=embedding_dim,
            hidden_size=hidden_dim,
            batch_first=True,
            bidirectional=True
        )

        self.dropout = nn.Dropout(dropout)

        self.fc = nn.Linear(
            hidden_dim * 2,
            output_dim
        )

    def forward(self, text):

        embedded = self.embedding(text)

        output, (hidden, cell) = self.lstm(embedded)

        forward_hidden = hidden[-2]
        backward_hidden = hidden[-1]

        final_hidden = torch.cat(
            (forward_hidden, backward_hidden),
            dim=1
        )

        dropped = self.dropout(final_hidden)

        prediction = self.fc(dropped)

        return prediction


class NewsClassifier:

    def __init__(self, model_path):

        self.device = torch.device(
            "cuda" if torch.cuda.is_available() else "cpu"
        )

        checkpoint = torch.load(
            model_path,
            map_location=self.device,
            weights_only=False
        )

        self.vocab = checkpoint["vocab"]
        self.max_length = checkpoint["max_length"]
        self.class_names = checkpoint["class_names"]

        self.model = NewsBiLSTM(
            vocab_size=len(self.vocab),
            embedding_dim=checkpoint["embedding_dim"],
            hidden_dim=checkpoint["hidden_dim"],
            output_dim=checkpoint["output_dim"],
            dropout=checkpoint["dropout"]
        ).to(self.device)

        self.model.load_state_dict(
            checkpoint["model_state_dict"]
        )

        self.model.eval()

    def predict(self, article):

        if not isinstance(article, str) or not article.strip():
            raise ValueError("Please provide a valid news article.")

        cleaned_article = clean_text(article)

        encoded_article = encode_and_pad(
            cleaned_article,
            self.vocab,
            self.max_length
        )

        input_tensor = torch.tensor(
            [encoded_article],
            dtype=torch.long
        ).to(self.device)

        with torch.no_grad():

            outputs = self.model(input_tensor)

            probabilities = torch.softmax(
                outputs,
                dim=1
            )

            confidence, predicted_class = torch.max(
                probabilities,
                dim=1
            )

        predicted_category = self.class_names[
            predicted_class.item()
        ]

        probability_distribution = {
            self.class_names[i]: round(
                probabilities[0][i].item() * 100, 2
            )
            for i in range(len(self.class_names))
        }

        return {
            "predicted_category": predicted_category,
            "confidence": round(confidence.item() * 100, 2),
            "probabilities": probability_distribution
        }
