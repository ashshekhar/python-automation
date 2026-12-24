
# Implementing APIs which use unique keys
import os;
import requests;

baseUrl = 'https://api.openweathermap.org/data/2.5/forecast';


#Based on the API Call instructions on the website, we define the following
#APPID is a unique key generating on creating account on the baseUrl
parameters = {'APPID': os.environ['OPENWEATHER_API_KEY'],'q':'Seattle,US'}; 

response = requests.get(baseUrl,params=parameters);

# Printing the JSON Content
print(response.content);
