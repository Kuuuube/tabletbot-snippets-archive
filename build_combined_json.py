import json
import os

directory = "./json"
snippets = []

for json_file in os.listdir(directory):
    json_parsed = json.loads(open(directory + "/" + json_file).read())
    snippet = {
        "id": json_file.replace(".json", ""),
        "title": json_parsed["rawTitle"],
        "content": json_parsed["rawDescription"],
    }
    snippets.append(snippet)

with open("snippets_combined.json", "w") as output_file:
    output_file.write(json.dumps(snippets, indent = 4))
    output_file.write("\n")
