# TRACE FORWARD - get a feel for the application

## app.py

### SETUP
- Flask setup and API KEY extraction from env looks fine
### ROUTES
#### Home Route
- created context variable of dictionary that gives min_date of pass 5 days before max_date which is current date
- renders home.html and passes context dictionary using kwaargs
#### Helper Function for Unit Letters (im assuming)
- turns units into different strings but looks fine
#### Results Route
- gets user input fine using args ^^^^ Check if its a form or url
- url looks fine and so does the params
- requests looks fine
1. would rename result_json to just result as it does turn the json into a python dictionary already anyways with .json() but still works
- the cibtet dictionary to send out with the result.htmls looks fine
#### Runing app
- looks fine

## templates

#### Base Html
- looks fine
#### Home Html
- extends and bloxk content seems fine
2. context from the route doesnt seem to have been used
- looks fine otherwise
#### Results Html
- extends and bloxk content seems fine
- looks fine


# TRACE BACKWARD - right after assessing using trace forward to actually fine bugs

1. 
app.py ... in results
    'city': result_json['name'],
KeyError: 'name'
- ---- print(result_json) after sending request: 127.0.0.1 - - [26/Oct/2026 09:03:22] "GET / HTTP/1.1" 200 -
{'cod': '400', 'message': 'Nothing to geocode'}
- ---- print(city, units) after getting units: returns None for both
- inconsistency with form name in html, changed python side names
- getting inputs now but still getting 400 error
- checking weather api params needed: change place to q
2. 
app.py ... in results
    'temp': result_json['main']['temperature'],
KeyError: 'temperature'
- ---- print(result.url) after adding result = requests.get(url, params=params): grabbed and pasted url to browser search and checked json struture for temp - changed 'temp': result_json['main']['temparature'] to 'temp': result_json['main']['temp']