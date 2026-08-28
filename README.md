# Python Learning Assistant

一个面向 Python 语法初学者的 AI 学习助手。

## 项目介绍

这是我在学习 Python、MySQL、Streamlit 和大模型 API 的过程中制作的一个小型 AI Agent 项目。

项目希望解决 Python 初学者在学习语法过程中遇到的问题，尤其针对中文和英文 Python 学习环境之间的术语理解差异。

与直接使用通用大模型不同，本项目会先从自己整理的 Python 知识库中检索相关内容，再将检索结果交给大模型进行整理和解释。

## 核心流程

用户提出问题

↓

Agent 分析用户问题

↓

提取相关 Python 知识点

↓

查询 MySQL 知识库

↓

将知识库内容与用户问题交给大模型

↓

生成适合 Python 初学者的回答

## 主要功能

- Python 知识库检索
- 中文 / 英文 Python 术语匹配
- 基于知识库的大模型回答
- Streamlit 网页聊天界面
- 多轮对话
- 历史会话保存
- 可自定义助手名称和教学方式

## 项目结构

```text
python-learning-assistant
│
├── main.py
├── agent.py
├── database.py
├── prompt.py
├── load_knowledge_to_mysql.py
├── python_learning.sql
├── README.md
├── requirements.txt
└── .gitignore