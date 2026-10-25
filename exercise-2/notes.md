# TRACE FORWARD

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
1. is a form so args should be form in the request
2. context from the route doesnt seem to have been used
- looks fine otherwise
#### Results Html
- extends and bloxk content seems fine
- looks fine