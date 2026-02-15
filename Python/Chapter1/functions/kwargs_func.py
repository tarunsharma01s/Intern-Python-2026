# Problem: Create a function that accepts any number of keyword arguments and prints them in the format key: value.

def dictinaory(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}:{value}")

dictinaory(Name="Tarun",Power="Teleportation",SuperPower="Flash")
dictinaory(Name="Rahul",Power="Atomic",SuperPower="Control")
dictinaory(Name="Shruti",Power="Speed",SuperPower="Flying")