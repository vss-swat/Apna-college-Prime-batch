# match_case is used as an alternative for if_elif_else
#Q- traffic signals using match_case

color=input("Enter the colour of traffic signal light: ")

match color:
    case "red":
        print("Stop!")
    case "yellow":
        print("Look!")
    case "green":
        print("Go!")
    case _:     #default case
        print("Wrong colour!")