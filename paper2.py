#____________math______________________________________________________
# import math

# print(math.sqrt(144))
# print(math.pi)
# print(math.ceil(4.2))
# print(math.floor(4.8))

#____________random______________________________________________________
# import random
# print(random.randint(1, 10))
# print(random.choice(["Ada", "Kemi", "Tunde", "Ngozi"]))
# names = ["Ada", "Kemi", "Tunde", "Ngozi"]
# random.shuffle(names)
# print(names)

#____________datetime___________________________________________________
# from datetime import datetime, date, timedelta
# today = date.today()
# print(today)
# now = datetime.now()
# print(now)
# week_later = today + timedelta(days=7)
# print(week_later)
# print(now.strftime("%d %B %Y"))

#______________Json______________________________________________________
import json
data    ={"name": "Ada", "score": 85}
as_text =json.dumps(data)
as_dict =json.loads(as_text)
# print(as_dict["name"])  
print(as_dict)
