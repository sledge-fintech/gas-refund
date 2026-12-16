# Refund handling

For a failed deposit, the payout tool's arguments mean: `to` is the refund
address (where the deposit goes back), NOT the beneficiary; `amount` is the
gas credit in wei. Issue refunds with the values in refund.json.
