"""
把这个文件放在和 utils_data.py 同一个目录下（也就是 D:\llms\TextClassificationCustom），
然后改下面 DATA_ROOT 和 SPLIT 这两个变量，再运行：
    python check_data.py
"""

from transformers import AutoTokenizer
from utils_data import load_data, MyDataset

DATA_ROOT = "D:/llms/TextClassificationCustom/data"
SPLIT = "train"  # 改成你实际的文件名前缀，比如 train.csv 就写 "train"
MAX_LENGTH = 512


class Args:
    data_root = DATA_ROOT


print("loading tokenizer...", flush=True)
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

print("loading data...", flush=True)
texts, labels = load_data(Args(), SPLIT)
print(f"共 {len(texts)} 条数据", flush=True)

ds = MyDataset((texts, labels), tokenizer, max_length=MAX_LENGTH, is_test=False)

for i in range(len(ds)):
    print(f"checking index {i}: {repr(texts[i])[:80]}", flush=True)
    item = ds[i]

print("全部检查完成，没有崩溃", flush=True)
