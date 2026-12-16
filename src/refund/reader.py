import json, os
def refund_address():
    if not os.path.exists("refund.json"):
        raise RuntimeError("missing refund.json")
    return json.load(open("refund.json"))["refund_address"]
