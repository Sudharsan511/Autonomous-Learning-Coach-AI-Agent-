import json

def update_topics(goal):

    try:
        with open("topics.json","r") as f:
            data=json.load(f)
    except:
        data={"topics":[]}

    if goal not in data["topics"]:
        data["topics"].append(goal)

    with open("topics.json","w") as f:
        json.dump(data,f,indent=4)

    return data