# from providers.groq_provider import call_groq

# def get_llm_response(prompt: str):

#     try:
#         response = call_groq(prompt)

#         return response

#     except Exception as e:

#         print("Groq Error:", e)

#         return {
#             "error": "All providers failed"
#         }
        
        
        


from app.services.llm_router import route_llm_request

def get_llm_response(prompt: str):

    print("MY ROUTER IS RUNNING")

    try:
        response = route_llm_request("groq", prompt)
        return response

    except Exception as e:
        print("Groq Error:", e)

        return {
            "error": str(e)
        }
