def parse_hl7_message(message):
    data = {
        "patient_id": "",
        "patient_name": "",
        "test_name": "",
        "result": ""
    }

    try:
        segments = message.strip().split("\n")

        for segment in segments:
            fields = segment.split("|")

            if fields[0] == "PID":
                data["patient_id"] = fields[3]
                data["patient_name"] = fields[5]

            elif fields[0] == "OBR":
                data["test_name"] = fields[4]

            elif fields[0] == "OBX":
                data["result"] = fields[5]

    except Exception as e:
        data["error"] = str(e)

    return data