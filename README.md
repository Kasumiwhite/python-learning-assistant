# Python Learning Assistant

A knowledge-based AI learning assistant for Python beginners.

[English](#python-learning-assistant) | [中文说明](#中文说明)

## Overview

This is a personal learning project built while I am learning Python, MySQL,
Streamlit, and AI Agent development.

The goal is to build a Python learning assistant that is easier for beginners
to understand than a general-purpose AI assistant. The assistant first searches
my own Python knowledge base and then asks the large language model to organize
and explain the retrieved knowledge.

The project also focuses on the difficulty of understanding Python terminology
across Chinese and English learning environments.

## Why I Built This Project

While learning Python, I found that some explanations from general-purpose
large language models can assume programming knowledge that beginners do not
have.

I also have a friend studying Python in an English-speaking environment.
For learners who study Python in English, matching Chinese terms with English
terms such as `列表 / list` and `函数 / function` can sometimes be confusing.

This project is an attempt to solve these problems with a small,
knowledge-based AI assistant.

## Core Workflow

```text
User Question
      |
      v
LLM-based Keyword Extraction
      |
      v
MySQL Python Knowledge Base
      |
      v
Retrieved Knowledge
      |
      v
Prompt Construction
      |
      v
DeepSeek
      |
      v
Beginner-friendly Answer
```

The key idea is that the model should answer based on the provided knowledge
base instead of freely relying on its general knowledge.

## Features

- MySQL-based Python knowledge base
- LLM-based keyword extraction from user questions
- Knowledge retrieval based on the extracted concepts
- Prompt template management
- DeepSeek API integration
- Streaming AI responses
- Streamlit web interface
- Conversation history
- Create, load, and delete conversation sessions
- Custom assistant name and teaching style
- Chinese-English Python terminology support

## Knowledge Base

The current knowledge base covers topics including:

- Basic syntax
- Conditional statements
- Loops
- Functions
- Data containers
- Files
- Exceptions, modules, and packages
- Object-oriented programming

Each knowledge record currently contains fields such as:

```text
id
point
english_term
category
content
keywords
```

## Technology Stack

- Python
- MySQL
- PyMySQL
- Streamlit
- OpenAI SDK
- DeepSeek API

## Project Structure

```text
python-learning-assistant/
│
├── main.py                       # Streamlit interface and user interaction
├── agent.py                      # Agent workflow and LLM interaction
├── database.py                   # MySQL connection and knowledge retrieval
├── prompt.py                     # Prompt templates
├── load_knowledge_to_mysql.py    # Knowledge base import script
├── python_learning.sql           # Database initialization script
├── README.md                     # Project documentation
├── requirements.txt              # Python dependencies
└── .gitignore                    # Files excluded from Git
```

## Getting Started

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Set up MySQL

Create the required database and table using the SQL initialization file:

```text
python_learning.sql
```

You can also use the provided Python import script to load the knowledge base.

### 3. Configure environment variables

The project expects the DeepSeek API key to be available through:

```text
DEEPSEEK_API_KEY
```

Do not put API keys or database passwords directly into source code.

You also need to configure your local MySQL connection information before
running the application.

### 4. Run the application

```bash
streamlit run main.py
```

The application will open in your browser.

## Current Status

This project is still under development.

### Completed

- [x] MySQL knowledge base
- [x] Python knowledge retrieval
- [x] LLM-based keyword extraction
- [x] Prompt management
- [x] DeepSeek API integration
- [x] Streaming response handling
- [x] Streamlit chat interface
- [x] Conversation history
- [x] Session management
- [x] Custom assistant name and teaching style

### Planned Improvements

- [ ] Better contextual retrieval for follow-up questions
- [ ] More reliable Chinese-English terminology matching
- [ ] More accurate knowledge retrieval
- [ ] Better handling of questions outside the knowledge base
- [ ] More polished user interface
- [ ] Deployment
- [ ] Further refactoring and code quality improvements

## Design Philosophy

The project separates the main responsibilities into different modules:

```text
main.py
    -> User interface

agent.py
    -> Agent workflow and LLM calls

database.py
    -> Knowledge retrieval

prompt.py
    -> Prompt templates
```

The project currently uses a simple modular function-based design. More complex
object-oriented structures may be considered as the project grows.

## Feedback & Suggestions

I am still learning Python and AI Agent development, so this project is far
from perfect.

I would really appreciate constructive feedback from developers and Python
learners.

In particular, feedback about the following areas would be very helpful:

- Python learning experience
- Knowledge retrieval
- Agent design
- Prompt design
- Code structure
- User interface
- Chinese-English terminology support

Feel free to open an Issue if you find a bug, have a better implementation,
or have an idea for a useful feature.

Thank you for taking the time to review this project!

---

# 中文说明

## 项目简介

这是我在学习 Python、MySQL、Streamlit 和 AI Agent 开发过程中制作的一个
个人学习项目。

项目的目标是制作一个面向 Python 初学者的学习助手。

和直接使用通用大模型不同，本项目会先从我自己整理的 Python 知识库中
检索相关知识，再将检索结果交给大模型进行整理和解释。

我希望它能够用更加通俗易懂的方式帮助 Python 初学者理解语法，同时帮助
在中文和英文学习环境之间切换的用户理解 Python 术语。

## 为什么做这个项目

在学习 Python 的过程中，我发现一些通用大模型的回答有时会默认用户已经
具备一定的编程基础，因此对于初学者来说并不总是容易理解。

另外，我有朋友在英语环境中学习 Python。像：

```text
列表 -> list
函数 -> function
变量 -> variable
```

这样的中英文术语对应，有时也会造成理解困难。

所以我尝试制作这样一个 Python 学习助手。

## 核心流程

```text
用户提出问题
      ↓
大模型分析并提取相关知识点
      ↓
查询 MySQL Python 知识库
      ↓
获得相关知识
      ↓
将知识填入 Prompt
      ↓
交给 DeepSeek
      ↓
生成适合初学者的回答
```

项目最重要的设计原则是：

> **回答应该严格以提供的知识库内容为主要依据，而不是让大模型自由发挥。**

## 当前功能

- Python 知识库
- 大模型关键词提取
- MySQL 知识检索
- Prompt 独立管理
- DeepSeek API 调用
- 流式输出
- Streamlit 网页聊天界面
- 历史会话
- 新建、加载和删除会话
- 自定义助手昵称
- 自定义教学方式
- 中英文 Python 术语支持

## 当前项目状态

项目目前仍在持续开发。

### 已完成

- [x] MySQL 知识库
- [x] Python 知识检索
- [x] 大模型关键词提取
- [x] Prompt 管理
- [x] DeepSeek API 调用
- [x] 流式回答
- [x] Streamlit 聊天界面
- [x] 历史会话
- [x] 会话管理
- [x] 助手昵称和教学方式设置

### 后续计划

- [ ] 更好的多轮上下文检索
- [ ] 更可靠的中英文术语匹配
- [ ] 提高知识检索准确率
- [ ] 更好地处理知识库之外的问题
- [ ] 继续完善 UI
- [ ] 完成项目部署
- [ ] 继续重构和优化代码

## 项目说明

这是一个学习型个人项目。

我希望通过这个项目记录自己从 Python 基础学习，到 MySQL、Streamlit，
再到 AI Agent 开发实践的过程。

也欢迎大家指出其中的问题，并帮助我继续改进这个项目。

