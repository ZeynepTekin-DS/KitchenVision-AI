🍳 KitchenVision-AI: Deep Learning-Based Kitchenware Classification System

APPLICATION LINK (Hugging Face): 

https://huggingface.co/spaces/zeynepptkn/KitchenVision-AI --- https://github.com/ZeynepTekin-DS/KitchenVision-AI

PROJECT SUMMARY: 📖 This study was developed to identify and classify modern kitchenware (cup, fork, glass, knife, plate, spoon) with high precision through visual data. By analyzing complex object morphologies, metallic reflections, and transparent textures, the project offers an end-to-end AI solution for smart kitchen assistants and inventory management systems.
METHODS USED:

Advanced Transfer Learning (EfficientNetB3): 🧠 The project is based on the EfficientNetB3 architecture, developed by Google and optimized for both speed and accuracy. Built upon pre-trained ImageNet weights, this structure was fine-tuned to detect the edges, textures, and form characteristics of kitchen objects.

Performance Stability: ⚖️ The model exhibited elite performance, achieving a validation accuracy (val_accuracy) of 0.9559 (95.59%). The perfect alignment between the training and validation curves proves that the model does not overfit and generalizes flawlessly to real-world data.
DATA PREPROCESSING & AUGMENTATION:

Dynamic Data Augmentation: 🖇️ To increase dataset diversity, augmentation techniques such as 30-degree rotation, horizontal shifting, 20% zoom, and horizontal flipping were applied. This allowed the model to recognize objects from different angles and challenging perspectives.

Targeted Preprocessing: 🛠️ Images were scaled to 300x300, the required input size for EfficientNetB3, and color channels were normalized. Additionally, the 4th channel (alpha) errors stemming from PNG files were stabilized through an RGB conversion layer.
KEY RESULTS:

High Precision Inference: 🏆 In random sampling tests, the model demonstrated 100% inference success despite metallic reflections on spoons or the transparency of glasses. High confidence scores of 99.70% in live tests document the system's reliability.

Critical Insights: 📊 Analysis revealed that the model is strongest in form-based differentiation (e.g., Plate vs. Fork), while the most attention-demanding area was the distinction between Spoons and Forks due to similar handle geometries. However, these complexities were minimized through the Fine-Tuning process (MAE: 0.1381 loss).
NOTES:

Interactive Interface: 🎨 Thanks to the user-friendly interface developed with Streamlit, when a kitchenware photo is uploaded, the AI identifies the object and displays the confidence rate on the screen within seconds.

Production Deployment: ☁️ The model architecture and weights were optimized in .weights.h5 format and deployed live on Hugging Face Spaces. This represents the transformation of an academic study into a functional "AI product."

 [!IMPORTANT]

    Model Storage Notice: Due to GitHub's file size limits, the trained model file could not be uploaded here. However, you can access the model file and the fully functional application via the Hugging Face link provided at the top of this page.

Prepared By: Zeynep Tekin

Date: April 15, 2026