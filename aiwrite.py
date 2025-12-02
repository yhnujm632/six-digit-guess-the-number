import random
import names

listofcharacters = [names.get_first_name(), names.get_first_name(), names.get_first_name(), names.get_first_name(), names.get_first_name()]

listofverbstop = ['said things to', 'attacked', 'was kind to', 'was unkind to', 'cold-shouldered']

listofverbsfa = ['was being', 'felt', 'acted', 'did things like he/she was']

listofadj = ['girrafe-like', 'angry', 'unhappy', 'happy', 'joyful']

format = random.randint(0, 2)
c1 = " "
c2 = " "

def hi():
  
  print(listofcharacters)
  if format == 0:
    c1 = listofcharacters[random.randint(0, 4)]
    c2 = listofcharacters[random.randint(0, 4)]
    if c1 == c2:
      c2 = "himself/herself"
    return c1 + " " + listofverbstop[random.randint(0, 4)] + " " + c2 + ". "
  elif format == 1:
    c1 = listofcharacters[random.randint(0, 4)]
    c2 = listofcharacters[random.randint(0, 4)]
    if c1 == c2:
      c2 = "himself/herself"
    return c1 + " " + listofverbsfa[random.randint(0, 4)] + " " + listofadj[random.randint(0, 4)] + ". "
  
  else:
    c1 = listofcharacters[random.randint(0, 4)]
    c2 = listofcharacters[random.randint(0, 4)]
    if c1 == c2:
      c2 = "himself/herself"
    return "This happened since " + c1 + " " + listofverbsfa[random.randint(0, 4)] + " " + listofadj[random.randint(0, 4)] + ", and so he/she decided to do what he/she did. "
  
