import streamlit as st
import tensorflow as tf
from tensorflow.keras import layers, models, optimizers
from tensorflow.keras.applications import EfficientNetB3
from PIL import Image
import numpy as np

# --- Page Configuration ---
st.set_page_config(page_title="Kitchenware Classifier AI", layout="centered")

# Custom CSS for centering
st.markdown("""
    <style>
    .centered-text { text-align: center; }
    .stImage { display: flex; justify-content: center; }
    </style>
    """, unsafe_allow_html=True)

# --- 1. Header & Image ---
st.markdown("<h1 class='centered-text'>🍳 Kitchenware Recognition System</h1>", unsafe_allow_html=True)
st.image("https://bakeyy.com/cdn/shop/collections/kitchenware-bakeyy-com.jpg?v=1741775181", use_container_width=True)

# --- 2. Model Loading Section ---
@st.cache_resource
def load_my_model():
    # Rebuild the architecture to match training
    base_model = EfficientNetB3(weights='imagenet', include_top=False, input_shape=(300, 300, 3))
    base_model.trainable = False 

    model = models.Sequential([
        base_model,
        layers.GlobalAveragePooling2D(),
        layers.BatchNormalization(),
        layers.Dropout(0.3),
        layers.Dense(256, activation='relu'),
        layers.Dropout(0.2),
        layers.Dense(6, activation='softmax')
    ])
    
    # Load weights
    model.load_weights("mutfak_modeli_weights.weights.h5")
    return model

model = load_my_model()
class_names = ['cup', 'fork', 'glass', 'knife', 'plate', 'spoon']

# --- 3. File Upload & Inference ---
uploaded_file = st.file_uploader("Upload a kitchenware photo...", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    # 1. Image Loading and Conversion (RGB fix for 4-channel PNGs)
    image = Image.open(uploaded_file).convert('RGB')
    st.image(image, caption='Uploaded Image', use_container_width=True)
    
    st.write("🔎 **Analyzing the image...**")
    
    # 2. Preprocessing
    img = image.resize((300, 300))
    img_array = tf.keras.preprocessing.image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    # Important: EfficientNet specific preprocessing
    img_array = tf.keras.applications.efficientnet.preprocess_input(img_array)

    # 3. Prediction
    predictions = model.predict(img_array)
    pred_class = np.argmax(predictions)
    confidence = np.max(predictions) * 100

    # --- 4. Display Results ---
    st.success(f"### Prediction: **{class_names[pred_class].upper()}**")
    st.info(f"Confidence Level: **%{confidence:.2f}**")