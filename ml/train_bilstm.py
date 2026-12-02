'''Minimal BiLSTM text-classification scaffold. Use a properly sized labelled dataset for meaningful training.'''
import argparse
import pandas as pd
import torch
from torch import nn
from torch.utils.data import Dataset, DataLoader
from collections import Counter

class TextDataset(Dataset):
    def __init__(self, frame, vocab=None):
        self.texts = frame["text"].astype(str).tolist()
        self.labels = frame["label"].astype(int).tolist()
        tokens = [t.lower().split() for t in self.texts]
        if vocab is None:
            counts = Counter(t for row in tokens for t in row)
            vocab = {"<pad>": 0, "<unk>": 1}
            for word, _ in counts.most_common(): vocab[word] = len(vocab)
        self.vocab = vocab
        self.rows = [[vocab.get(t, 1) for t in row] or [1] for row in tokens]
    def __len__(self): return len(self.labels)
    def __getitem__(self, i): return torch.tensor(self.rows[i]), torch.tensor(self.labels[i])

def collate(batch):
    xs, ys = zip(*batch)
    width = max(len(x) for x in xs)
    padded = torch.zeros(len(xs), width, dtype=torch.long)
    for i, x in enumerate(xs): padded[i, :len(x)] = x
    return padded, torch.stack(ys)

class BiLSTMClassifier(nn.Module):
    def __init__(self, vocab_size, embedding_dim=64, hidden_dim=64):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embedding_dim, padding_idx=0)
        self.lstm = nn.LSTM(embedding_dim, hidden_dim, batch_first=True, bidirectional=True)
        self.classifier = nn.Linear(hidden_dim * 2, 2)
    def forward(self, x):
        outputs, _ = self.lstm(self.embedding(x))
        mask = (x != 0).unsqueeze(-1)
        pooled = (outputs * mask).sum(1) / mask.sum(1).clamp(min=1)
        return self.classifier(pooled)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default="data/answer_pairs.csv")
    parser.add_argument("--epochs", type=int, default=10)
    args = parser.parse_args()
    frame = pd.read_csv(args.data)
    dataset = TextDataset(frame)
    loader = DataLoader(dataset, batch_size=8, shuffle=True, collate_fn=collate)
    model = BiLSTMClassifier(len(dataset.vocab))
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
    loss_fn = nn.CrossEntropyLoss()
    for epoch in range(args.epochs):
        model.train(); total = 0.0
        for x, y in loader:
            optimizer.zero_grad(); loss = loss_fn(model(x), y); loss.backward(); optimizer.step(); total += loss.item()
        print(f"epoch={epoch+1} loss={total/len(loader):.4f}")
    torch.save({"state_dict": model.state_dict(), "vocab": dataset.vocab}, "models_bilstm.pt")
    print("Saved models_bilstm.pt (training scaffold; evaluate on held-out data before use).")

if __name__ == "__main__": main()
