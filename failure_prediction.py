import torch
import torch.nn as nn
import torch.optim as optim


# 1. The LSTM Model Architecture
class RULPredictor(nn.Module):
    def __init__(self, input_size=2, hidden_size=50, num_layers=2):
        super(RULPredictor, self).__init__()
        self.hidden_size = hidden_size
        self.num_layers = num_layers

        # input_size=2 (Load, Temperature)
        self.lstm = nn.LSTM(input_size, hidden_size, num_layers, batch_first=True, dropout=0.2)

        # Fully connected layer to map hidden state to 1 RUL value
        self.fc = nn.Linear(hidden_size, 1)

    def forward(self, x):
        # Initialize hidden state and cell state
        h0 = torch.zeros(self.num_layers, x.size(0), self.hidden_size).to(x.device)
        c0 = torch.zeros(self.num_layers, x.size(0), self.hidden_size).to(x.device)

        # out: tensor of shape (batch_size, seq_length, hidden_size)
        out, _ = self.lstm(x, (h0, c0))

        # We only care about the output of the LAST time step in the sequence
        out = self.fc(out[:, -1, :])
        return out


# 2. Setup & Hyperparameters
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model = RULPredictor(input_size=2, hidden_size=64, num_layers=2).to(device)

criterion = nn.MSELoss()  # Standard for RUL (regression)
optimizer = optim.Adam(model.parameters(), lr=0.001)


# 3. Example Data Prep (Logic)
# Suppose seq_length is 30 (looking at the last 30 minutes to predict RUL)
# input_data shape: (batch_size, 30, 2)
# target_rul shape: (batch_size, 1)

def train_step(inputs, targets):
    model.train()
    inputs, targets = inputs.to(device), targets.to(device)

    # Forward pass
    outputs = model(inputs)
    loss = criterion(outputs, targets)

    # Backward pass and optimization
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    return loss.item()


print("Model ready for Load + Temperature RUL prediction.")