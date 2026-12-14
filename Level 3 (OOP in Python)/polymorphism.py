# '''Different animals make different sounds.
# - Dog → Barks
# - Cat → Meows
# - Cow → Moos
# But all perform the same action: sound().'''

# class Dog:

#     def sound(self):
#         print("Dog barks")


# class Cat:

#     def sound(self):
#         print("Cat meows")


# class Cow:

#     def sound(self):
#         print("Cow moos")


# d1 = Dog()
# c1 = Cat()
# c2 = Cow()

# d1.sound()
# c1.sound()
# c2.sound()


# # Polymorphism using a Common Function

# class dog():
#     def sound():
#         print("Dog Barks")

# class cat():
#     def sound():
#         print("Cat Meows")


# def make_sound(animal): 
#         animal.sound()

# d1=dog()
# c1=cat()

# make_sound(d1)
# make_sound(c1)


# Polymorphism using Inheritance  ############

class AIModel:

    def predict(self):
        print("AI Model is Predicting")

class CNN(AIModel):

    def predict(self):
        print("CNN Predicting Images ")

class RNN(AIModel):

    def predict(self):
        print("RNN is predicting sequences")

class ResNet(AIModel):

    def predict(self):
        print("ResNet is predicting images")


m1 = CNN()
m2 = RNN()
m3 = ResNet()


m1.predict
m2.predict
m3.predict



