def weather(a):
    if a=="autumn":
        return a + " has dry weather" 
    else:
        return a + " has very beautiful and good weather"
    
a=input("spring on autumn? ")
print(weather(a))