"""AI-assisted Core Python exercise with synthetic balances in whole rupees."""


def process_withdrawals(accounts, withdrawals):
    """Update balances in place for at most one request per account."""
    successful_withdrawals = {}
    failed_withdrawals = {}

    for account, amount in withdrawals.items():
        if (account not in accounts or type(amount) is not int
                or amount <= 0 or amount > accounts[account]):
            failed_withdrawals[account] = amount
            continue

        accounts[account] -= amount
        successful_withdrawals[account] = amount

    return successful_withdrawals, failed_withdrawals, sum(successful_withdrawals.values())


if __name__ == "__main__":
    accounts = {101: 25000, 102: 12000, 103: 5000, 104: 40000, 105: 18000}
    withdrawals = {101: 5000, 102: 15000, 103: 2000, 104: 10000, 105: 8000}
    opening_total = sum(accounts.values())
    successful, failed, total = process_withdrawals(accounts, withdrawals)

    assert accounts == {101: 20000, 102: 12000, 103: 3000, 104: 30000, 105: 10000}
    assert successful == {101: 5000, 103: 2000, 104: 10000, 105: 8000}
    assert failed == {102: 15000}
    assert total == 25000 == opening_total - sum(accounts.values())

    print("Remaining balances:", accounts)
    print("Successful withdrawals:", successful)
    print("Failed withdrawals:", failed)
    print("Total withdrawn:", total)

    # Exact balance, zero, negative, unknown account and boolean input.
    balances = {1: 100, 2: 50, 3: 40, 4: 10}
    requests = {1: 100, 2: 0, 3: -5, 99: 30, 4: True}
    result = process_withdrawals(balances, requests)
    assert result == ({1: 100}, {2: 0, 3: -5, 99: 30, 4: True}, 100)
    assert balances == {1: 0, 2: 50, 3: 40, 4: 10}
    assert process_withdrawals({}, {}) == ({}, {}, 0)
