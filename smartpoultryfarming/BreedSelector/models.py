from django.db import models
import google.generativeai as genai

# Create your models here.
class AiModel:
    def __init__(self,i1,i2,i3,i4,i5):
        self.pop=i1
        self.cc=i2
        self.loc=i3
        self.sa=i4
        self.o=i5

    def process(self):
        genai.configure(api_key="your api key")  #gemini model access key
        model = genai.GenerativeModel("gemini-2.5-flash")#update model over the time

        inputformat = (f'''select a breed of hen based on following input parameters Purpose/goal={self.pop},
                climate conditions={self.cc},space/size of poultry farm={self.sa},area/location = {self.loc}''')
        if self.o:inputformat+=f'and my others things to say {self.o}'
        inputformat=self.tune(inputformat)
        response = model.generate_content(inputformat)  # storing reply or response from api
        return response.text.replace("Advantages:", "\nAdvantages:") \
                                      .replace("Available Breeds:", "\nAvailable Breeds:") \
                                      .replace("Highly Recommended Breed:", "\nHighly Recommended Breed:") \
                                      .replace("Why:", "\nWhy:")
    def tune(self,pt):
        return f'{pt} and finally you have to say available breeds with their advantages and your highly recommended breed and metion why thats it without any extra'
