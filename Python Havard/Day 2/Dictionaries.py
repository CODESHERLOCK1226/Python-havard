'''students={
    "Hermoine":"Gryffindor",
    "Harry":"Gryffindor",
    "Ron":'Gryffindor',
}
for i in students:
    print(i, students[i], sep=',')'''
#lists of dictionaries
students =[
    {"name": 'Aniket', "Year":'1', "Subject":"Fluid Kinematics"},
    {"name": 'Shraman', "Year":'1', "Subject":"Strength of materials"},
    {"name": 'Rohan', "Year":'2', "Subject":"Solid Dynamics"},
]
for student in students:
    print(student["name"],student["Year"],student["Subject"],sep=", ")