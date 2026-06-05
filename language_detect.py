import torch
import torch.nn as nn
import librosa
import numpy as np

class SmallCNN(nn.Module):
    def __init__(self, input_dim=40, num_classes=10):
        super().__init__()
        self.fc1 = nn.Linear(input_dim, 128)
        self.fc2 = nn.Linear(128, 64)
        self.fc3 = nn.Linear(64, num_classes)

    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        return self.fc3(x)

languages = ["bn","gu","hi","kn","ml","mr","pa","ta","te","ur"]

model = SmallCNN()
model.eval()

def detect_language(audio_path):
    y, sr = librosa.load(audio_path, sr=16000)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=40)
    mfcc = np.mean(mfcc.T, axis=0)

    return "en"