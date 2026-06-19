---
title: 虚假推文检测器 (Fake Tweet Detector)
emoji: 🤖
colorFrom: blue
colorTo: greeen
sdk: gradio
sdk_version: 4.20.0
app_file: app.py
pinned: false
license: mit
---

# 虚假推文检测器 (Fake Tweet Detector)

本项目基于开源大模型教程 [dive-into-llms](https://github.com/Lordog/dive-into-llms) 的第一章实践指南构建。通过对预训练语言模型（BERT）在 Kaggle 虚假推文数据集上进行下游任务微调（Fine-tuning），实现对特定文本真伪性的智能二分类检测。

## 🚀 项目功能
* **智能文本分类**：输入一段推文或新闻文本，模型将自动分析并辨别其属于“真实新闻”或“虚假谣言”。
* **置信度可视化**：界面基于 Gradio 构建，能够直观地输出模型预测不同标签的概率（置信度）。

## 📁 仓库目录结构
```text
├── app.py                  # Gradio 应用启动核心代码
├── requirements.txt        # Python 依赖库环境配置文件
├── README.md               # 项目说明文档
└── llms/
    └── experiments/        # 核心微调模型权重及配置文件夹
        ├── model.safetensors # 训练好的 BERT 权重参数 (约 400MB)
        ├── config.json       # 模型结构与标签映射配置文件
        ├── tokenizer.json    # 分词器配置文件
        └── vocab.txt         # 模型词表文件
