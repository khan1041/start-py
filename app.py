

location = "Deep Jungle"
tiger_spotted = True
base_distances = [120, 65, 25]

adjusted_distances = [d - 15 for d in base_distances]
friends = ["Shimul", "Manik", "Rashed"]

for friend, dist in zip(friends, adjusted_distances):
  if tiger_spotted and dist <= 40:
    print(
        f"{friend}: Tiger spotted! Distance is {dist}m - Stay quiet and back"
        " away slowly!"
    )
  elif dist <= 80:
    print(
        f"{friend}: Alert in {location}! Distance is {dist}m - Keep eyes on the"
        " tiger."
    )
  else:
    print("all okay")