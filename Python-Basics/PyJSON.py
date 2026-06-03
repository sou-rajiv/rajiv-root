import requests

indiaweathers = requests.get("https://api.weather.gov/alerts/urn:oid:2.49.0.1.840.0.4d84eb7f72d547ef49b64f141b94d0dd34670d95.002.1")
inputjson = indiaweathers.json()
print("Weather Alerts in Indiana:")
##print(json)


for alert in inputjson["properties"]:
    geocode = inputjson["properties"]["geocode"]
    print(geocode);



ugclist = inputjson["properties"]["geocode"]["UGC"]
print("UGC Codes:")
for code in ugclist:
    print(code)


print("--------Printing UGC Codes using get() method-------- A list element from a dictionary that is enclosed with another dictionary")

ugc_list = inputjson.get("properties", {}).get("geocode", {}).get("UGC", [])
print(ugc_list[0])