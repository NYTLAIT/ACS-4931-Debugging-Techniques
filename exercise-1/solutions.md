# Solutions
## Bug 1: Pizzas aren't being displayed after creation

# DEBUGGING

## Going to TRACE FORWARD and see how the thing actually works first and look for any obvious bugs (more syntatic than logic)

#### APP CREATION AND MODELS
- Looks like config for app is fine except for the secret key; sqlalchemy with sqlite looks fine
1. secret key - b'_5#y2L"F4Q8z\n\xec]/' - is not going to work with b, unsure about \n working for that
- class enums looks fine
- models look fine
- created after; app.context looks fine
APP CREATION AND MODELS LOOKS OKAY EXCEPT FOR THE SECRET KEY
#### ROUTES
------ HOME ROUTE (/ GET)
- gets all pizzas that are not fulfilled and renders them
------ PIZZA ORDER ROUTE (/order GET)
- renders template with the class enums ^^^^ MAKE SURE TO CHECK HOW THE CLASSES ARE USED IN THE HTML
------ PIZZA ORDER ROUTE (/order POST)
- grabs name, size, and crust type and toppings
1. for - toppings_list = request.form.get('toppings') - toppings_list varibale does not get used after
- pizza object gets created with the name, size, and crust type
- for loop is trying to loop over the toppings but loops over the ToppingType class instead
1. Related to first 1.; ToppingType is not a list but a class and most likely need toppings_list variable that wasnt used earlier
- added to session
2. add to session but not committed so not in the database
- flash looks fine and tries to return to home page
3. url for not used correctly; using route name instead of function name
------ FULFILL ROUTE (/fulfill POST)
- grabs the id of the pizza from the client and looks it up in the database; stores pizza in a variable
- sets that pizzas fulfilled value to True
- session.adds pizza
1. session.add isnt necessary but shouldnt break it
- session.commits the changes
- flash return message of order being complete and redirects to home correctly ^^^^ MUST CHECK - unsure if the pizza object is still in scope after commit
------ RUNNING APP
- looks fune
#### HTMLS
------ BASE HTML
- head looks fine
- flash message loop looks fine
- block content looks fine
------ HOME HTML
- extends correctly and uses block content
- Link to order page looks fine
- for loop for pizza orders looks fine
- extracts value from enums right in size and crust type
- fulfill form seems good ^^^^ HAVE TO CHECK ROUTE LATER BUT WELL JUST LEAVE UNLESS SOMETHING ARISES WHEN BACKWARD TRACE
------ ORDER HTML
- extends correctly and uses block content
- uses name and value fine ^^^^ MUST CHECK THE NAMES LATER BUT WELL DO THAT WHEN ALERTS ARISE IN BACKEND OR SOME
- loops seem fine



