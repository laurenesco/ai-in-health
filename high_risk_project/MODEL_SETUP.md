## Creating a CheXNet Dupe

1. Setup

- Open a Colab or Kaggle GPU notebook and install PyTorch, torchvision, Captum and pytorch-grad-cam.
- Download a pneumonia chest X-ray dataset (e.g. the Kaggle pediatric set).
- Split the data by patient, not by image, to avoid leakage.

2. Prepare the data

- Resize to 224×224 and convert to 3 channels.
- Normalize with ImageNet mean and standard deviation.
- Use light augmentation (small rotations and brightness shifts), but no flips if left/right matters.

3. Load the pretrained model

- Load DenseNet-121 with ImageNet weights from torchvision.
- Inspect the architecture and note the final classifier layer.

4. Swap the final layer

- Replace the classifier with a 2-class output (normal vs. pneumonia).
- Optionally freeze the early layers first.

5. Fine-tune

- Train the new head, then unfreeze and train the rest at a lower learning rate.
- Handle class imbalance (weighted loss or resampling).
- Track training and validation loss and stop early if validation worsens.

6. Evaluate

- Report AUROC, sensitivity, specificity and the confusion matrix on a held-out test set.

7. Explain (XAI)

- Generate Grad-CAM heatmaps for correct and incorrect predictions.
- Compare with Integrated Gradients.
- Run sanity checks: weight randomization and deletion/insertion curves.

8. Critique and write-up

- Look for shortcut learning (text markers, borders, scanner artifacts).
- Discuss whether you'd trust the model clinically and what would need to change.