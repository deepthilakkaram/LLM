# from litellm import completion

# def call_ollama(prompt: str):
#     res = completion(
#         model="ollama/llama3",
#         messages=[{"role": "user", "content": prompt}]
#     )
#     return res["choices"][0]["message"]["content"]



from litellm import completion

def call_ollama(prompt: str):

    response = completion(
        model="ollama/llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["choices"][0]["message"]["content"]
