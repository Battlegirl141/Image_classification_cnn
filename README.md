# 🧠 Image Classification with CNN (PyTorch)

This project demonstrates an image classification pipeline using Convolutional Neural Networks (CNNs) built with PyTorch and Torchvision.
It includes model training, evaluation, and live image prediction.

## 📁 Project Structure

Image_Class_CNN.ipynb → Main notebook for model training and evaluation.

Live_prediction.ipynb → Notebook for testing the trained model on new, unseen images.

### 🚀 Features

Uses PyTorch and Torchvision for building and training CNNs.

Includes data augmentation and transformation pipelines.

Supports train/validation splitting and DataLoader for efficient training.

Visualizes training progress using Matplotlib.

Performs live image predictions with custom inputs.

### ⚙️ Requirements

Install the dependencies with:

pip install -r requirements.txt


requirements.txt

torch>=2.0.0
torchvision>=0.15.0
matplotlib>=3.7.0
numpy>=1.24.0

## 📊 Results

The model achieved 100% accuracy on the test data.
However, this unusually high score is likely due to the small dataset size, which may have caused overfitting.
With a larger and more diverse dataset, the accuracy would give a more realistic measure of model performance.

### 🖼️ Live Prediction

The Live_prediction.ipynb notebook demonstrates how to:

Load a trained CNN model.

Perform prediction on a single image or a batch.

Display the image along with its predicted label.

## 💡 Future Improvements

Use a larger dataset to avoid overfitting.

Add data augmentation (rotation, flipping, scaling, etc.).

Implement transfer learning with pretrained models like ResNet or MobileNet.

Save and load models using torch.save() and torch.load() for deployment.

### 📜 License

This project is open-source and available under the MIT License

## 👤 Author

### Aktan Asanbaev

Data & Process Analyst | Junior Machine Learning Engineer

📧 https://www.linkedin.com/in/aktan-asanbaev-84317b352/
