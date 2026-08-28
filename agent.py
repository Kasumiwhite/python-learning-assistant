from database import search_knowledge
import os
from openai import OpenAI
from prompt import system_prompt,extract_prompt
import json

#创建与ai大模型交互的客户端对象
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com")

# #创建关键词提取函数（第一版：粗糙匹配）
# def extract_keyword(question):
#     keyword_list = [
#         "字面量",
#         "变量",
#         "if",
#         "判断",
#         "while",
#         "for",
#         "循环",
#         "函数",
#         "列表",
#         "字典",
#         "类",
#         "对象"]
#
#     result_list = []
#
#     for k in keyword_list:
#         if k in question:
#             result_list.append(k)
#
#     return result_list

#关键词提取函数（大模型语义理解）
def extract_keyword(question):
    final_prompt = extract_prompt.format(
    question = question
    )
    # 与ai大模型进行交互
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {"role": "system", "content": final_prompt},
            {"role":"user","content":question}
        ],
        stream=False,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )
    try:
        return json.loads(response.choices[0].message.content)

    except:
        return []




#创建agent入口函数
def run_agent(question):
    #第一步：根据用户提示词提取关键词
    knowledge_result = []
    result_list = extract_keyword(question)
    content = ""

    #第二步：根据关键词查找知识库
    if result_list:
        for i in result_list:
            knowledge_result.extend(search_knowledge(i))

    #第三步：返回查询结果
        for j in knowledge_result:
            content += j

        return content


    else:
        return "未查询到知识"

#将知识库内容交给大模型，让大模型生成最终回答
def generate_answer(question,name,style,messages):
    knowledge = run_agent(question)
    final_prompt = system_prompt.format(
        name=name,
        style= style,
        knowledge=knowledge
    )
    # 与ai大模型进行交互
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {"role": "system", "content":  final_prompt},
            *messages,  # 会话记忆
        ],
        stream=True,        #流式输出
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )

    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content
            yield content

if __name__ == '__main__':
    question = input("请输入您的问题：")
    print(generate_answer(question))

