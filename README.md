# 🐶 Image Classification for a City Dog Show

## 📌 Project Overview
This project uses pre-trained Convolutional Neural Networks (CNNs) to classify images as **dogs or not dogs**, and to identify the **breed of dogs**.

The goal is to determine which CNN architecture performs best among:
- AlexNet
- ResNet
- VGG

---

## 🎯 Objectives
1. Identify whether an image contains a dog or not.
2. Classify the correct breed of dog (if the image is a dog).
3. Compare performance of different CNN models.
4. Measure execution time for each model.

---

## 🛠️ Technologies Used
- Python
- PyTorch
- Torchvision
- PIL (Pillow)

---

## 📊 Results

Model	    Correct Dogs%	          Correct Not-Dogs%	      Correct Breed%
AlexNet    	100%	                    100%	              80%
ResNet	    100%                    	90%	                  90%
VGG	        100%	                    100%                  93.3%


---

## 🏆 Conclusion
VGG achieved the best performance overall.
It correctly classified all dog and non-dog images.
It also achieved the highest accuracy in identifying dog breeds (~93%).

---

## ⏱️ Runtime Comparison
AlexNet: Fastest
ResNet: Medium
VGG: Slowest but most accurate