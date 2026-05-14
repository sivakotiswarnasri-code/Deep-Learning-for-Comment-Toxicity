import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# LOAD MODEL
model = load_model("model/toxicity_model.h5")

# LOAD TOKENIZER
with open("model/tokenizer.pkl", "rb") as file:
    tokenizer = pickle.load(file)


def predict_toxicity(text):

    sequence = tokenizer.texts_to_sequences([text])

    padded = pad_sequences(sequence, maxlen=200)

    prediction = model.predict(padded)[0][0]

    return prediction