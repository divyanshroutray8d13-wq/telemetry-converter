import json, unittest, datetime

# load files
with open("data-1.json", "r", encoding="utf-8") as f:
    jsonData1 = json.load(f)

with open("data-2.json", "r", encoding="utf-8") as f:
    jsonData2 = json.load(f)

with open("data-result.json", "r", encoding="utf-8") as f:
    jsonExpectedResult = json.load(f)


# -------------------------
# FORMAT 1 CONVERSION
# -------------------------
def convertFromFormat1(jsonObject):

    locationParts = jsonObject["location"].split("/")

    result = {
        "deviceID": jsonObject["deviceID"],
        "deviceType": jsonObject["deviceType"],
        "timestamp": jsonObject["timestamp"],  # already ms
        "location": {
            "country": locationParts[0],
            "city": locationParts[1],
            "area": locationParts[2],
            "factory": locationParts[3],
            "section": locationParts[4]
        },
        "data": {
            "status": jsonObject["operationStatus"],
            "temperature": jsonObject["temp"]
        }
    }

    return result


# -------------------------
# FORMAT 2 CONVERSION
# -------------------------
def convertFromFormat2(jsonObject):

    # ISO → milliseconds
    dt = datetime.datetime.fromisoformat(
        jsonObject["timestamp"].replace("Z", "+00:00")
    )
    timestamp = int(dt.timestamp() * 1000)

    result = {
        "deviceID": jsonObject["device"]["id"],
        "deviceType": jsonObject["device"]["type"],
        "timestamp": timestamp,
        "location": {
            "country": jsonObject["country"],
            "city": jsonObject["city"],
            "area": jsonObject["area"],
            "factory": jsonObject["factory"],
            "section": jsonObject["section"]
        },
        "data": {
            "status": jsonObject["data"]["status"],
            "temperature": jsonObject["data"]["temperature"]
        }
    }

    return result


# -------------------------
# MAIN ROUTER
# -------------------------
def main(jsonObject):

    if jsonObject.get("device") is None:
        return convertFromFormat1(jsonObject)
    else:
        return convertFromFormat2(jsonObject)


# -------------------------
# TESTS
# -------------------------
class TestSolution(unittest.TestCase):

    def test_sanity(self):
        self.assertEqual(
            json.loads(json.dumps(jsonExpectedResult)),
            jsonExpectedResult
        )

    def test_dataType1(self):
        self.assertEqual(
            main(jsonData1),
            jsonExpectedResult,
            "Converting from Type 1 failed"
        )

    def test_dataType2(self):
        self.assertEqual(
            main(jsonData2),
            jsonExpectedResult,
            "Converting from Type 2 failed"
        )


if __name__ == "__main__":
    unittest.main()