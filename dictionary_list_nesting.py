capitals={
    "France":"paris",
    "Germany":"berlin",
}
#*** Nested list in Dictionary***
travel_log={
    "France":["paris","Lille","Dijon"],
    "Germany":["berlin","Stuttgart"],
}

#*** To print Lille
print(travel_log["France"][1])

nested_list=["A","B",["C","D"]]
#*** to print D
print(nested_list[2][1])

travel_log={
    "France":{
        "cities_visited":["paris","Lille","Dijon"],
        "total_visits":12,
    },
    "Germany":{
        "cities_visited":["berlin","Stuttgart","Hamburg"],
        "total_visits":5,
    },
}

#*** to print stuttgart
print(travel_log["Germany"]["cities_visited"][1])