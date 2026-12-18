'''Discussion, Unit 6:
Question 1: Dictionaries for Shipment Tracking
A Python dictionary maps each unique shipment ID (key) to its tracking details (value), enabling direct retrieval without scanning records sequentially (Mohbey & Acharya, 2023; Wang, 2022).'''

#################################################################################################################################################################################
                                     #PYTHON CODE BEGINS
#################################################################################################################################################################################

print('Welcome to the Shipment Tracking System!\n')
print('This Interactive Program Shows the Status and Destination of Each Shipment using Dictionary Data Structure.\n')


shipments = {'SHP100': ['In Transit', 'New York'],   'SHP101': ['Delivered', 'Los Angeles'], 'SHP102': ['Pending', 'Chicago'],
            'SHP103': ['In Transit', 'Houston'],     'SHP104': ['Delivered', 'Phoenix'],     'SHP105': ['Pending', 'Philadelphia'],
            'SHP106': ['In Transit', 'San Antonio'], 'SHP107': ['Delivered', 'San Diego'],   'SHP108': ['Pending', 'Dallas'],
            'SHP109': ['In Transit', 'Austin']}


def updating(id, status, destination):
   if id in shipments.keys():
       shipments[id] = [status, destination]
       print(f'Shipment ID {id} has been updated successfully.')
   else:
       print('Shipment ID not found. Please enter a valid Shipment ID.')
   return shipments


def deleting(id):
   if id in shipments.keys():
       del shipments[id]
       print(f'Shipment ID {id} has been deleted successfully.')
   else:
       print('Shipment ID not found. Please enter a valid Shipment ID.')
   return shipments


def adding(id, status, destination):
   if id not in shipments.keys():
       shipments[id] = [status, destination]
       print(f'Shipment ID {id} has been added successfully.')
   else:
       print('Shipment ID already exists. Please enter a unique Shipment ID.')
   return shipments


def display(id):
   if id in shipments.keys():
       print(f'Shipment ID: {id}, Status: {shipments[id][0]}, Destination: {shipments[id][1]}')
   else:
       print('Shipment ID not found. Please enter a valid Shipment ID.')


while True:
   print('\nFor updating shipment status, enter 1;')
   print('For Deleting a Shipment Status, enter 2;')
   print('For Adding a New Shipment, enter 3;')
   print('For Displaying a Shipment, enter 4.')
   print('To end the operation, enter 5.')


   choice = input('\nEnter your choice: ')


   if choice == '1':
       shipment_id = input('Enter the Shipment ID: ')
       status = input('Enter the shipment status: ')
       destination = input('Enter the shipment destination: ')
       updating(shipment_id, status, destination)
   elif choice == '2':
       shipment_id = input('Enter the Shipment ID: ')
       deleting(shipment_id)
   elif choice == '3':
       shipment_id = input('Enter the Shipment ID: ')
       status = input('Enter the shipment status: ')
       destination = input('Enter the shipment destination: ')
       adding(shipment_id, status, destination)
   elif choice == '4':
       shipment_id = input('Enter the Shipment ID: ')
       display(shipment_id)
   elif choice == '5':
       print('Ending the operation.')
       break
   else:
       print('Invalid choice. Please enter a number from 1 to 5.')


#################################################################################################################################################################################
                                     #PYTHON CODE ENDS
#################################################################################################################################################################################


'''Why Dictionaries Beat Lists in Logistics
Lookup speed: Dictionaries jump straight to a shipment ID, whereas lists have to check items one by one from the start until they find a match (Wang, 2022).
Data integrity & clarity: Keys enforce uniqueness and self-documenting access (shipments["SHP103"]) instead of brittle positional indexes.

Question 2: Dictionary Views and CRUD Operations
keys(), values(), and items() return dynamic view objects over a dictionary, allowing live inspection and reporting without copying the dataset (Mohbey & Acharya, 2023).
Update, Add, and Remove Operations'''

#################################################################################################################################################################################
                                     #PYTHON CODE BEGINS
#################################################################################################################################################################################
shipments = {
    "SHP103": ["In Transit", "Houston"],
    "SHP104": ["Delivered", "Phoenix"],
}

# Update status
shipments["SHP103"][0] = "Delivered"

# Add a new shipment
shipments["SHP110"] = ["Pending", "Seattle"]

# Remove a completed shipment
completed_id = "SHP104"
if completed_id in shipments and shipments[completed_id][0] == "Delivered":
    del shipments[completed_id]

#################################################################################################################################################################################
                                     #PYTHON CODE ENDS
#################################################################################################################################################################################



#################################################################################################################################################################################
                                     #PYTHON CODE BEGINS
#################################################################################################################################################################################
#Reporting Summaries with keys(), values(), and items()
print("Shipment IDs:", list(shipments.keys()))
print("Current Statuses:", [info[0] for info in shipments.values()])

for shipment_id, (status, destination) in shipments.items():
    print(f"{shipment_id} -> {status} ({destination})")

#################################################################################################################################################################################
                                     #PYTHON CODE ENDS
#################################################################################################################################################################################

'''Operational Impact
Accuracy: Unpacking items() keeps IDs, statuses, and destinations aligned in one pass.
Readability: View methods make reporting intent explicit in audits and dispatch scripts.
Efficiency: Views reflect mutations immediately and avoid duplicate memory allocations during daily runs (Wang, 2022).


Question 3: Sets for Regional Delivery Analysis
Python sets store unordered, unique elements and support mathematical set algebra, making them well-suited for comparing regional coverage (Mohbey & Acharya, 2023; Wang, 2022).
Set Operations Example'''

#################################################################################################################################################################################
                                     #PYTHON CODE BEGINS
#################################################################################################################################################################################

North = {"New York", "Dallas", "Miami"}
South = {"Miami", "Atlanta", "Dallas"}
print("In This Interactive Program You Will Be Able to Perform Various Set Operations on Two Sets of Cities: North and South.")


while True:
   print("\n For the following operations, please enter the corresponding number:")
   print("1. Union")
   print("2. Intersection")
   print("3. Difference")
   print("4. Symmetric Difference")
   print("5. Add a City to a Set")
   print("6. Remove a City from a Set")
   print("7. Exit")


   choice = input("Enter your choice (1-7): ")


   if choice == '1':
       result = North.union(South)
       print("Union of North and South:", result)
   elif choice == '2':
       result = North.intersection(South)
       print("Intersection of North and South:", result)
   elif choice == '3':
       result = North.difference(South)
       print("Difference of North and South (North - South):", result)
   elif choice == '4':
       result = North.symmetric_difference(South)
       print("Symmetric Difference of North and South:", result)
   elif choice == '5':
       set_choice = input("Which set would you like to add a city to? (North/South): ")
       city = input("Enter the name of the city to add: ")
       if set_choice.lower() == 'north':
           North.add(city)
           print(f"{city} has been added to the North set.")
       elif set_choice.lower() == 'south':
           South.add(city)
           print(f"{city} has been added to the South set.")
       else:
           print("Invalid set choice. Please choose either 'North' or 'South'.")
   elif choice == '6':
       set_choice = input("Which set would you like to remove a city from? (North/South): ")
       city = input("Enter the name of the city to remove: ")
       if set_choice.lower() == 'north':
           North.discard(city)
           print(f"{city} has been removed from the North set.")
       elif set_choice.lower() == 'south':
           South.discard(city)
           print(f"{city} has been removed from the South set.")
       else:
           print("Invalid set choice. Please choose either 'North' or 'South'.")
   elif choice == '7':
       print("Exiting the program. Goodbye!")
       break
   else:
       print("Invalid choice. Please enter a number between 1 and 7.")

#################################################################################################################################################################################
                                     #PYTHON CODE ENDS
#################################################################################################################################################################################


'''Purpose of Each Operation
Union (| / union): Consolidates the total service footprint across regions without duplicates.
Intersection (& / intersection): Identifies overlap cities for load balancing, hub sharing, or backup routing.
Difference (- / difference): Isolates region-specific coverage (e.g., North - South shows cities only North handles).
Symmetric difference (^ / symmetric_difference): Highlights non-overlapping markets when auditing territory boundaries (used in your draft menu).
Handling Duplicates and Data Quality
Sets automatically discard duplicate entries on insertion and provide average membership checks, preventing double-counted routes, 
casing/entry collisions (once normalized), and stale regional lists (Wang, 2022).'''


#################################################################################################################################################################################
                                     #REFERENCES
#################################################################################################################################################################################
#Mohbey, K. K., & Acharya, M. (2023). Basics of Python programming: A quick guide for beginners. Bentham Science Publishers.
#Wang, W. (2022). Beginning programming all-in-one for dummies. John Wiley & Sons, Incorporated.
