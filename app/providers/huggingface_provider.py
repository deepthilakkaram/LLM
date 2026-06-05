from litellm import completion

def call_huggingface(prompt: str):
    res = completion(
        model="huggingface/meta-llama/Llama-3-8b-instruct",
        messages=[{"role": "user", "content": prompt}]
    )
    return res["choices"][0]["message"]["content"]











# from litellm import completion

# def call_huggingface(prompt):

#     response = completion(
#         model="huggingface/meta-llama/Llama-3-8b-instruct",
#         messages=[
#             {
#                 "role":"user",
#                 "content":prompt
#             }
#         ]
#     )

#     return response["choices"][0]["message"]["content"]