# Question 10: Modules in a larger project
# This simple example shows how separate modules can handle separate tasks.
# Keep Q10_account.py and Q10_transactions.py in the same folder.

import Q10_account
import Q10_transactions

Q10_account.show_customer("Asha")
Q10_transactions.deposit(500)

# Expected Output:
# Customer: Asha
# Deposit amount: 500
