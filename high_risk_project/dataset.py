from PIL import Image
from torch.utils.data import Dataset

class ChestXrayDataset(Dataset):
    """Loads chest X-rays listed in a DataFrame with 'path' and 'label' columns."""

    def __init__(self, df, transform):
        self.df = df
        self.transform = transform

    def __len__(self):
        return len(self.df)

    def __getitem__(self, index):
        row = self.df.iloc[index]
        image = Image.open(row["path"]).convert("RGB")
        return self.transform(image), int(row["label"])