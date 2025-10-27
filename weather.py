import xml.etree.ElementTree as ET
import requests

API_KEY = "2aff849e59b9490f9f040111252010"

def query_city(city: int) -> str:
    response = requests.get(f"https://api.weatherapi.com/v1/current.xml?key={API_KEY}&q={city}&aqi=no")
    if response.status_code == 200:
        return response.text
    else: 
        return "<root></root>"

def from_root_to_condition_text(root):
    current = root.find("current")
    condition = current.find("condition")
    condition_text = condition.find("text")
    return condition_text.text

def from_root_to_temp_text(root):
    current = root.find("current")
    temp_c = current.find("temp_c")
    return temp_c.text



def main():
    city = input("Which city do you want to check: ")
    
    # query the city weather xml
    weather_xml = query_city(city)
    
    # convert weather_xml to ElementTree
    root = ET.fromstring(weather_xml)

    # parse to get the element text
    temp_text = from_root_to_temp_text(root)
    condition_text = from_root_to_condition_text(root)

    print(f"The weather of {city} is {condition_text}, the temperature is {temp_text}c. ")
main()
