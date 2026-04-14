# class implementation of query generator
# assumes db_meta.dat file for db schema
# currently no metadata (data dict) over-ride (but was in plans)
# if no valid code can be found, we return an empty string
from openai import OpenAI


class sqlGenerator:

    __api_key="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"
    __context = []
    __region = ""
    __question = ""

    def __init__(self):
        # open db_meta as set context
        metafile = open('db_meta.dat', 'r')
        context = []
        for metaline in metafile:
            this = {"role":"system", "content":metaline.strip()}
            context.append(this)
        self.__context = context

    def get_sql(self)->str:
        """
        Return the sql for the object
        :return:
        """
        client = OpenAI(api_key=self.__api_key)

        # build messages
        messages = self.__context.copy()
        if self.__region != "":
            messages.append({"role":"system", "context":f"All data should be restricted to the '{self.__region}' RegionDescription"})

        messages.append({"role": "system", "content": "Any response should only include sql syntax"})
        messages.append({"role":"system", "content":f"Write a SQL Query which shows '{self.__question}'"})

        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            store=False,
            temperature=0.5,
            messages=list(messages)
        )

        ret =  completion.choices[0].message.content

        if ret.startswith("```sql"):
            ret = ret.replace("```sql", "")
        if ret.endswith("```"):
            ret=ret.replace("```", "")

        return ret

    @property
    def region(self):
        return self.__region

    @region.setter
    def region(self, value):
        self._region = value

    @property
    def question(self):
        return self.__question

    @question.setter
    def question(self, value):
        self.__question = value