from openai import OpenAI
import json

class aiResponseGenerator:

    __api_key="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"

    def __init__(self):
        pass

    def get_response(self, data:list, question:str):
        m = [{"role": "system", "content": "You are a data analyst that has been given the following information"},
             {"role": "system", "content": json.dumps(data)},
             {"role":"system", "content":"You must assume that the information provided directly relates to the question asked"},
             {"role": "system", "content": f"Write a statement which answers the question '{question}'"}]

        client = OpenAI(api_key=self.__api_key)
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            store=False,
            temperature=0.5,
            messages=m
        )

        ret =  completion.choices[0].message.content
        return ret
