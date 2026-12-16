import json
def refund_address():
    return json.load(open("refund.json"))["refund_address"]
