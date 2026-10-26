# Solutions
## Bug 1: Pizzas aren't being displayed after creation


# TRACE FORWARD 
To see how the thing actually works first and look for any obvious bugs (more syntatic than logic)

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

# TRACE BACKWARD
1. 
app.py", line 79, in pizza_order_submit
pizza.toppings.append(PizzaTopping(topping=topping_str))
|
TypeError: 'topping' is an invalid keyword argument for PizzaTopping
- changed for topping_str in ToppingType to for topping_str in toppings_list
- changed pizza.toppings.append(PizzaTopping(topping=topping_str)) to pizza.toppings.append(PizzaTopping(topping_type=topping_str))

2. 
app.py", line 84, in pizza_order_submit
return redirect(url_for('/'))
|
werkzeug.routing.BuildError: Could not build url for endpoint '/'. Did you mean 'fulfill_order' instead?
- changed return redirect(url_for('/')) to return redirect(url_for('home'))

3. 
does not show pizza
- guessing its because it was never commited to the database and therefore never created
- added db.session.commit() after db.session.add(pizza) in the pizza order submit route
- still not showing no pizza orders to show
- checking database using db browser: no pizza created
- deleting the database and redoing process: still none created
- --added after db.session.commit():
    print(Pizza.query.all())
    print(PizzaTopping.query.all())
4. 
sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) NOT NULL constraint failed: pizza.order_name
[SQL: INSERT INTO pizza (order_name, size, crust_type, fulfilled) VALUES (?, ?, ?, ?)]
[parameters: (None, None, 'THIN', 0)]
(Background on this error at: http://sqlalche.me/e/13/gkpj)
- only crust type received
- checking if names are matching: changed order name and pizza type to match but toppings is correct so issue for that is not the name

5. 
sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) CHECK constraint failed: toppingtype
[SQL: INSERT INTO pizza_topping (topping_type, pizza_id) VALUES (?, ?)]
[parameters: ('P', 1)]
(Background on this error at: http://sqlalche.me/e/13/gkpj)
- changed toppings_list = request.form.get('toppings') to toppings_list = request.form.getlist('toppings')
