import os
import shutil

# Mapping original files to professional names and folders
# Note: 'files' lists the current names to look for and rename
structure = {
    "01-Image-Foundations": {
        "old_files": ["25ai60r11_assignment_1.py", "25AI60R11_Assignment_1.ipynb"],
        "new_name": "Image_Foundations_BitPlane_Analysis",
        "title": "Image Foundations & Bit-Plane Analysis",
        "desc": "Foundational analysis of image information density and noise impact using bit-plane slicing.",
        "features": [
            "Color Space Analysis: RGB and HSV channel decomposition.",
            "Bit-Plane Slicing: Extracting 8 individual bit-planes to identify significant image information.",
            "Noise Analysis: Evaluating the impact of Gaussian noise on MSB vs. LSB reconstruction."
        ]
    },
    "02-Spatial-Feature-Extraction": {
        "old_files": ["25ai60r11_assignment_2_vc.py", "25AI60R11_Assignment2.ipynb"],
        "new_name": "Spatial_Filtering_Edge_Detection",
        "title": "Spatial Filtering & Edge Detection",
        "desc": "Implementation of spatial domain operators for feature extraction and enhancement.",
        "features": [
            "Sobel Operator: Custom design to detect 45-degree edges.",
            "Image Exposure: Statistical classification into over/under-exposed categories.",
            "Gabor Filters: Multi-scale texture feature extraction."
        ]
    },
    "03-Frequency-Analysis": {
        "old_files": ["25AI60R11_Assignment_3.py", "25AI60R11_Assignment_3.ipynb"],
        "new_name": "Frequency_Domain_Analysis_DFT",
        "title": "Fourier Analysis & Image Watermarking",
        "desc": "Implementation of 2D Discrete Fourier Transform (DFT) from scratch for frequency analysis.",
        "features": [
            "DFT/IDFT from Scratch: Mathematical implementation without built-in library functions.",
            "Magnitude Spectrum: Centered log-transformed visualization of image frequencies.",
            "Digital Watermarking: Embedding information in the mid-band frequency spectrum."
        ]
    },
    "04-Classical-Vision-ML": {
        "old_files": ["25ai60r11_assignment4.py", "25AI60R11_assignment4.ipynb"],
        "new_name": "Hough_Transform_GLCM_Classification",
        "title": "Object Detection & Texture Classification",
        "desc": "Combining geometric feature extraction with statistical machine learning.",
        "features": [
            "Hough Transform: Line detection via parameter space accumulator analysis.",
            "GLCM Features: Extraction of Contrast, Energy, and Homogeneity properties.",
            "SVM Pipeline: Support Vector Machine classification for land-cover categorization."
        ]
    },
    "05-Neural-Networks-Scratch": {
        "old_files": ["25ai60r11_assignment_6.py", "25AI60R11_Assignment_6.ipynb"],
        "new_name": "Neural_Network_From_Scratch",
        "title": "Neural Networks from Scratch (NumPy)",
        "desc": "End-to-end implementation of a Multi-layer Perceptron (MLP) for regression tasks.",
        "features": [
            "Backpropagation: Manual implementation of gradient descent and weight updates using NumPy.",
            "Hidden Layer Optimization: Tuning neuron counts and activation functions.",
            "Performance Benchmark: Comparative analysis against Scikit-learn's MLPRegressor."
        ]
    },
    "06-Deep-Learning-Vision": {
        "old_files": ["25ai60r11_assignment5 (1).py", "25AI60R11_assignment5 (1).ipynb", "25ai60r11_assignment7.py", "25AI60R11_Assignment7.ipynb"],
        "new_name": "Semantic_Segmentation_MultiTask_CNN",
        "title": "Deep Vision: Segmentation & Multi-Task Learning",
        "desc": "Advanced Convolutional Neural Network (CNN) architectures for complex computer vision tasks.",
        "features": [
            "Semantic Segmentation: Implementation of the UNet architecture in PyTorch.",
            "Multi-Task CNN: Dual-head architecture for simultaneous Age regression and Ethnicity classification.",
            "Optimization: Use of Jaccard Index (IoU) and custom Loss weighting."
        ]
    },
    "07-Ensemble-Methods": {
        "old_files": ["25ai60r11_assignment8.py", "25AI60R11_Assignment8.ipynb"],
        "new_name": "AdaBoost_Regressor_From_Scratch",
        "title": "Ensemble Learning: AdaBoost.R2",
        "desc": "Implementing the AdaBoost.R2 boosting algorithm from first principles.",
        "features": [
            "Boosting Logic: Iterative weight updates based on prediction error.",
            "Weak Learners: Utilization of Decision Tree stumps as base estimators.",
            "Regression: Application on the Concrete Compressive Strength dataset."
        ]
    },
    "08-Dimensionality-Reduction": {
        "old_files": ["25ai60r11_assignment9.py", "25AI60R11_assignment9.ipynb"],
        "new_name": "PCA_and_Eigenface_Recognition",
        "title": "PCA & Eigenface Recognition",
        "desc": "Dimensionality reduction using Principal Component Analysis for face verification.",
        "features": [
            "PCA from Scratch: Eigenvalue decomposition and feature subspace projection.",
            "Eigenfaces: Visualizing the principal components of the Olivetti faces dataset.",
            "Face Recognition: Classification using K-Nearest Neighbors in reduced dimensions."
        ]
    },
    "09-Unsupervised-Learning": {
        "old_files": ["25ai60r11_assignment10.py", "25AI60R11_Assignment10 (1).ipynb"],
        "new_name": "KMeans_Clustering_From_Scratch",
        "title": "Unsupervised Learning: K-Means++",
        "desc": "Implementing centroid-based clustering with optimized initialization.",
        "features": [
            "K-Means++: Intelligent initialization of cluster centroids to ensure faster convergence.",
            "Cluster Metrics: Evaluation via Silhouette Score and Adjusted Rand Index.",
            "Feature Analysis: Clustering the UCI Seeds dataset for biological categorization."
        ]
    }
}

# 1. Folders, Renaming, and Sub-READMEs
for folder, data in structure.items():
    os.makedirs(folder, exist_ok=True)
    
    # Process and rename files
    for old_file in data['old_files']:
        if os.path.exists(old_file):
            ext = os.path.splitext(old_file)[1]
            new_filename = f"{data['new_name']}{ext}"
            shutil.move(old_file, os.path.join(folder, new_filename))
            print(f"Renamed and Moved: {old_file} -> {folder}/{new_filename}")

    # Generate sub-folder README
    with open(os.path.join(folder, "README.md"), "w") as f:
        f.write(f"# {data['title']}\n\n")
        f.write(f"## Overview\n{data['desc']}\n\n")
        f.write("## Key Features\n")
        for feat in data['features']:
            f.write(f"- {feat}\n")
        f.write("\n## Technologies Used\n")
        f.write("- Python, NumPy, OpenCV, Scikit-learn, PyTorch (Modules 03, 05, 06)\n")

# 2. Main Global README
with open("README.md", "w") as f:
    f.write("# Machine Learning & Computer Vision Portfolio\n")
    f.write("### IIT Kharagpur | M.Tech AI\n\n")
    f.write("A comprehensive collection of end-to-end Machine Learning implementations, from mathematical foundations to deep learning architectures.\n\n")
    f.write("## Repository Index\n")
    for folder in sorted(structure.keys()):
        f.write(f"- **[{structure[folder]['title']}](./{folder})**: {structure[folder]['desc']}\n")

print("\nSuccess: Files renamed, folders structured, and all documentation generated!")