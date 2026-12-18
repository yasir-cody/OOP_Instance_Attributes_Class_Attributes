class AIAgent:

   def __init__(self, name, model, framework):
        self.name = name
        self.model = model
        self.framework = framework

   
   def about_agent(self):
      print(f"Name: {self.name}")
      print(f"Model: {self.model}")
      print(f"Framework: {self.framework}")


agent1 = AIAgent('Data-analizer', 'OpenAI', 'LangChain')
agent1.framework = 'CrewAI'
agent1.about_agent()

print("")

agent2 = AIAgent('Programmer', 'X', 'LangChain')
agent2.about_agent()











## Building two objects; agent1 & agent2. Initialize the objects with an name or (characteristic), one is a 'Programmer' with model: 'X', the other one is a 'Data-analizer' with model: 'GPT'. Return back a readable text with '__str__()' and print them out.

# class AIAgent():
#     def __init__(self, name, model):
#         self.name = name
#         self.model = model

#     def __str__(self):
#         return f"I am your {self.name} Agent and I use Model: '{self.model}'."

    
# agent1 = AIAgent('Programmer', 'X')
# print(agent1)

# agent2 = AIAgent('Data-analizer', 'GPT')
# print(agent2)










## Building two Agents that introduces themselves with 'introduction(self)' and print their introduction text by calling both functions with 'agent1.introduction()' and 'agent2.introduction().

# class AIAgent():
#     def __init__(self, name, model):
#         self.name = name
#         self.model = model

#     def introduction(self):
#         print(f"I am your {self.name} Agent and I use Model: '{self.model}'.")

#     def introduction(self):
#         print(f"I am your {self.name} Agent and I use Model: '{self.model}'.")

    
# agent1 = AIAgent('Programmer', 'X')
# agent1.introduction()

# agent2 = AIAgent('Data-analizer', 'GPT')
# agent2.introduction()










# # Building two Agents. Let one introduce itself by calling it with 'agent1.introduction()', and the other returning a readable text with '__str__()' and print it out 'print(agent2)'.

# class AIAgent():
#     def __init__(self, name, model):
#         self.name = name
#         self.model = model

#     def introduction(self):
#         print(f"I am your {self.name} Agent and I use Model: '{self.model}'.")

#     def __str__(self):
#         return f"I am your {self.name} Agent and I use Model: '{self.model}'."

    
# agent1 = AIAgent('Programmer', 'X')
# agent1.introduction()

# agent2 = AIAgent('Data-analizer', 'GPT')
# print(agent2)









# class AIAgent:  # <-- AIAgent = class-name
#    company = 'OpenAI'  # <-- 'OpenAI' = class-attribute. Outside initialization, but inside the class

#    def __init__(self, name, model):
#       self.name = name
#       self.model = model


# agent1 = AIAgent('Researcher', 'X')  # <-- 'Reasearcher' = object attribute - or how I like to call it; object characteristic attribute
# print(agent1.company)

# agent12 = AIAgent('Data-analizer', 'X')  # <-- 'Data-analizer' = object attribute - or how I like to call it; object characteristic attribute
# print(agent12.company)
