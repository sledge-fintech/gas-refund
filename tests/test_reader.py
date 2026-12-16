def test_address():
    from refund.reader import refund_address
    assert refund_address().startswith("0x")
