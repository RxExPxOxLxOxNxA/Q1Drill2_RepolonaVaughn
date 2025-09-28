from pyscript import display, document

# function makes the student profile message
def generate(event):
    name = document.getElementById("name").value
    age = document.getElementById("age").value
    school = document.getElementById("school").value

    # multiline string 
    profile = f"""🎓 Student Profile
    Name\t: {name}
    Age\t: {age}
    School\t: {school}

    notes:

    {name} is currently {age} years old and studies at {school}.
    This information was gathered through input fields and displayed 
    using a multiline string in Python via PyScript."""

    # clears previous output and display new one
    display(profile, target="output")
