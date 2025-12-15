from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt


#Pm5w1sxKOZTkfATSmg26dw==iHBLSvf03UE8ifm5

# Create your views here.

@csrf_exempt
def home(request):
     import json
     import requests 
     if request.method == 'POST':
        query = request.POST['query']
        api_url = 'https://api.api-ninjas.com/v1/nutrition?query='
        api_request = requests.get(api_url + query, headers = {'X-Api-Key':'Pm5w1sxKOZTkfATSmg26dw==iHBLSvf03UE8ifm5'})
        try:
               api = json.loads(api_request.content)
               print(api_request.content)
        except Exception as e:
               api = "oops! there was an error"
               print(e)
        return render(request,'home.html',{'api':api}) 
     else:
        return render(request,'home.html',{'query':'Enter a valid query'})     
     
