#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import kagglehub

# Download latest version
path = kagglehub.dataset_download("crowww/a-large-scale-fish-dataset")

print("Path to dataset files:", path)


# In[99]:


from pathlib import Path
from typing import Any, Callable

import torchvision
import torch
from torchvision.transforms import v2
import matplotlib.pyplot as plt


# class DataSet(torchvision.datasets.DatasetFolder):
#   def __init__(self, root: str | Path, loader: Callable[[str], Any], extensions: tuple[str, ...] | None = None, transform: Callable[..., Any] | None = None, target_transform: Callable[..., Any] | None = None, is_valid_file: Callable[[str], bool] | None = None, allow_empty: bool = False) -> None:
#     super().__init__(root, loader, extensions, transform, target_transform, is_valid_file, allow_empty)

#   def is_valid_file(self):
def validFile(path):
  return not "GT" in path
    


# Load the dataset in "path/versions/2/NA_Fish_Dataset" folder
dataset = torchvision.datasets.ImageFolder(
    root=path + "/Fish_Dataset/Fish_Dataset",
    transform=v2.Compose([
        v2.Resize((224, 224)),
        v2.ToImage(),
        v2.ToDtype(torch.float32, scale=True),
    ]),
    is_valid_file=validFile
)

print(dataset.classes)
# Split the dataset into training and test sets, using only the folders with the fish name, not with "GT", these are the ground truth folders, for both training and test sets, we will use the same folders
indices = [i for i in range(len(dataset))]


g = torch.Generator().manual_seed(42)
n = len(dataset)

train_size = int(0.8 * len(indices))
test_size = int(0.1 * len(indices))

rest = n - train_size - test_size

training_data, test_data, _ = torch.utils.data.random_split(dataset, [train_size, test_size, rest])
# Split the dataset into training and test sets, using 80% of the data for training and 20% for testing
# split = int(0.8 * len(indices))
# training_data = torch.utils.data.Subset(dataset, indices[:split])
print(f"length of training data: {len(training_data)}")
# test_data = torch.utils.data.Subset(dataset, indices[split:])
print(f"length of test data: {len(test_data)}")

print(f"length of dataset: {len(dataset)}")


# In[92]:


from random import randint
from sys import stdout

# Vizualize some images from the training set
def show_images(dataset, num_images=9):
    print(len(dataset))
    fig, axes = plt.subplots(1, num_images, figsize=(30, 5))
    for i in range(num_images):
        num = randint(0, len(dataset))
        # print(i)
        # print(i* 1000, dataset[i *1000])
        image, label = dataset[i * 1000]
        # print(label)
        axes[i].imshow(image.permute(1, 2, 0))  # Change from (C, H, W) to (H, W, C)
        axes[i].set_title(f"Label: {label}")
        axes[i].axis('off')
    plt.show()

show_images(dataset)


# In[ ]:


# 10% of training and test data
train_size = int(0.1 * len(training_data))
test_size = int(0.1 * len(test_data))
train_index = torch.randperm(len(training_data), generator=g)[:train_size].tolist()
test_index = torch.randperm(len(test_data), generator=g)[:test_size].tolist()

training_data = torch.utils.data.Subset(training_data, train_index)
test_data = torch.utils.data.Subset(test_data, test_index)

# Make a classifier using a pretrained model, for example resnet18, and finetune it on the training set, then evaluate it on the test set, with labels being the fish names
model = torchvision.models.resnet18(pretrained=True)
model.fc = torch.nn.Linear(model.fc.in_features, len(dataset.classes))

# Define the loss function and optimizer
criterion = torch.nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# Train the model
num_epochs = 5
batch_size = 4
train_loader = torch.utils.data.DataLoader(training_data, batch_size=batch_size, shuffle=True, num_workers=0)

for epoch in range(num_epochs):
    model.train()
    running_loss = 0.0
    for images, labels in train_loader:
        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()
        running_loss += loss.item()
    
    print(f"Epoch [{epoch + 1}/{num_epochs}], Loss: {running_loss / len(train_loader):.4f}")

# Evaluate the model on the test set
test_loader = torch.utils.data.DataLoader(test_data, batch_size=batch_size, shuffle=False, num_workers=0)
model.eval()
correct = 0
total = 0
with torch.no_grad():
    for images, labels in test_loader:
        outputs = model(images)
        _, predicted = torch.max(outputs.data, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()

print(f"Accuracy of the model on the test images: {100 * correct / total:.2f}%")

