from pyscript import document

def check_eligibility(event):
    document.getElementById('result').innerHTML = ""

    registered = document.getElementById("registered").checked
    medical = document.getElementById("medical").checked
    grade_value = document.getElementById("grade").value
    section = document.getElementById("section").value
    result = document.getElementById("result")

    if grade_value == "" or section == "":
        result.innerHTML = "Please select a grade level and section."
        return

    if not registered and not medical:
        result.innerHTML = "You are not eligible. You must register and secure medical clearance."
        return
    
    if not registered:
        result.innerHTML = "You are not eligible. Please register online."
        return

    if not medical:
        result.innerHTML = "You are not eligible. Please secure a medical clearance."
        return

    grade = int(grade_value)

    team = ""
    image = ""

    if (grade == 7 and section == "Sapphire") or \
       (grade == 8 and section == "Topaz") or \
       (grade == 9 and section == "Sapphire") or \
       (grade == 10 and section == "Sapphire"):
        team = "Green Hornets"
        image = "https://i.postimg.cc/rp9GFMdL/Image-20260129-073102-367.jpg"

    elif (grade == 7 and section == "Topaz") or \
         (grade == 8 and section == "Sapphire") or \
         (grade == 9 and section == "Topaz") or \
         (grade == 10 and section == "Emerald"):
        team = "Yellow Tigers"
        image = "https://i.postimg.cc/CK4CLSZT/Image-20260129-073102-389.jpg"

    elif (grade == 7 and section == "Emerald") or \
         (grade == 8 and (section == "Emerald" or section == "Ruby")) or \
         (grade == 9 and section == "Emerald") or \
         (grade == 10 and section == "Ruby"):
        team = "Blue Bears"
        image = "https://i.postimg.cc/jjh6dtDF/blue-bears-(1).jpg"

    elif (grade == 7 and section == "Ruby") or \
         (grade == 8 and section == "Jade") or \
         (grade == 9 and section == "Ruby") or \
         (grade == 10 and section == "Topaz"):
        team = "Red Bulldogs"
        image = "https://i.postimg.cc/pdBQXR9H/Image-20260129-073102-405.jpg"

    else:
        result.innerHTML = "No team assignment found."
        return

    result.innerHTML = (
        "Congratulations! You are eligible to join the Intramurals.<br>"
        f"Assigned Team: <strong>{team}</strong><br>"
        f"<img src='{image}'>"
    )

