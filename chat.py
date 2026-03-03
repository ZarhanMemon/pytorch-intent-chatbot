import random
import json
import torch

from model import NeuralNet
from nltk_utils import bag_of_words, tokenize

# Use GPU if available, otherwise CPU for the model processing
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')


# Load intents file
with open('intention.json', 'r') as f:
    intents = json.load(f)


# Load trained data
data = torch.load("train_data.pth")


# Extract saved info
input_size = data["input_size"]
hidden_size = data["hidden_size"]
output_size = data["output_size"]
all_words = data["all_words"]
tags = data["tags"]
model_state = data["model_state"]


# Loading model 
model = NeuralNet(input_size, hidden_size, output_size).to(device)
model.load_state_dict(model_state)
model.eval()


bot_name = "SMART AI"


def get_response(msg):

    # Convert message to bag of words
    sentence = tokenize(msg)
    X = bag_of_words(sentence, all_words)
    X = torch.from_numpy(X.reshape(1, -1)).to(device)

    # Predict intent
    output = model(X)
    _, predicted = torch.max(output, dim=1)
    tag = tags[predicted.item()]

    # Confidence check - rechecking the resposes again by SOFTMAX as we dont do in MODEL.py
    probs = torch.softmax(output, dim=1)
    prob = probs[0][predicted.item()]


    # Return response if confidence is high
    if prob.item() > 0.75:
        for intent in intents['intents']:
            if tag == intent["tags"]:
                return random.choice(intent['responses'])

    # Fallback response
    return "I do not understand..."