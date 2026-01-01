from flask import json
import numpy as np
import pandas as pd 
from sklearn.metrics.pairwise import cosine_similarity
from read_chunks import create_embedding
import joblib
import requests

def create_embedding(text_list):
    # https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()["embeddings"] 
    return embedding

def inference(prompt, model):
    try:
        r = requests.post("http://localhost:11434/api/generate", json={
        "model": "deepseek-r1:1.5b",
        "prompt": prompt,
        "stream": False,
        "max_tokens": 512,
    })
        # response = r.json()
        # print(response)
        r.raise_for_status()
        data = r.json()

        if "response" in data and isinstance(data["response"], str):
            return data["response"]
        if "output" in data and isinstance(data["output"], str):
            return data["output"]
        
        return json.dumps(data, ensure_ascii=False, indent=2)
    except Exception as e:  
        return f"Error during inference: {str(e)}"


df = joblib.load(f"embeddings.joblib")  # replace 'your_file_name' with the actual file name

incoming_query = input("ask me a question: ")
question_embedding = create_embedding([incoming_query])[0]
#print("Question Embedding:", question_embedding)

# Calculate cosine similarity between the question embedding and each chunk embedding
# print(np.vstack(df['embedding'].values))
# print(np.vstack(df['embedding'].shape))

similarities = cosine_similarity(np.vstack(df['embedding']),[question_embedding]).flatten()
#print(similarities)
top_results = 3
max_index = similarities.argsort()[::-1][0:top_results]
#print(max_index)
new_df = df.loc[max_index]
#print(new_df[["title","number","text"]])

prompt = f''' I am teaching web development using sigma web development .Here are some video chunks contenting video title, video number, the test at that time, start time, end time:
{new_df[["title","number","text","start","end"]].to_json(orient="records")}
-----------------------
{incoming_query}
User asked this question related to the video chunks, you have to answer where and how much content is taught in the video chunks. If user asks unrelated question, tell him that you can only answer question related to the video chunks.
 '''

with open("prompt.txt","w") as f:
    f.write(prompt)

response_text = inference(prompt, model="deepseek-r1:1.5b")
print(response_text)

with open("response.txt", "w", encoding="utf-8") as f:
    f.write(response_text)

# for index, item in new_df.iterrows():
#     print(index, item['title'], item['number'], item["text"], item["start"], item["end"])
