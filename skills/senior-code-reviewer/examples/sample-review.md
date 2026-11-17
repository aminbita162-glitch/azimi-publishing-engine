# Sample Review

**Input:** A FastAPI endpoint that processes a payment refund.

```python
@app.post("/refund/{transaction_id}")
async def refund(transaction_id: str, amount: float, user: dict = Depends(get_current_user)):
    txn = db.execute(f"SELECT * FROM transactions WHERE id = '{transaction_id}'")
    if not txn:
        return {"error": "not found"}
    if amount > txn["amount"]:
        return {"error": "amount too large"}
    result = requests.post(
        f"{PAYMENT_PROVIDER_URL}/charges/{transaction_id}/refund",
        json={"amount": amount}
    )
    db.execute(f"UPDATE transactions SET status = 'refunded' WHERE id = '{transaction_id}'")
    return {"status": "ok"}
```

---

### Critical
- SQL injection via string interpolation in `transaction_id`
  Evidence: `db.execute(f"SELECT * FROM transactions WHERE id = '{transaction_id}'")` — `transaction_id` comes directly from the URL path with no validation or parameterization. The same pattern repeats in the `UPDATE` statement.
  Impact: An attacker can inject arbitrary SQL, read or modify any data in the `transactions` table, and potentially pivot to other tables.
  Required fix: Use parameterized queries or the ORM's built-in binding for both the `SELECT` and `UPDATE`. Validate `transaction_id` as a typed UUID or integer at the API boundary before any database call.

- Missing authorization check — any authenticated user can refund any transaction
  Evidence: `user` is resolved via `get_current_user` but never checked against `txn["user_id"]`. The endpoint accepts a `transaction_id` from the path with no ownership verification.
  Impact: Any authenticated user can issue refunds against any other user's transactions, causing direct financial loss.
  Required fix: After fetching the transaction, verify `txn["user_id"] == user["id"]` (or an admin role) before proceeding. Return 403 on mismatch.

### High
- No idempotency on the refund operation
  Evidence: The endpoint performs an external charge refund and a database update without any idempotency key or lock. A retry or duplicate request will issue a second refund.
  Impact: Duplicate refunds under network retries or client double-submission — direct financial loss.
  Required fix: Generate or accept an idempotency key, check it before calling the payment provider, and store the refund record atomically (transaction + unique constraint).

- No timeout on the outbound HTTP call to the payment provider
  Evidence: `requests.post(...)` is called without a `timeout` parameter.
  Impact: If the payment provider hangs, the request hangs indefinitely, exhausting server resources under load and leaving the user in an ambiguous state.
  Required fix: Set an explicit `timeout` (e.g., 10 seconds). Handle timeout as a distinct error — do not mark the transaction as refunded if the provider call did not complete.

- Database update not transactional with the provider call
  Evidence: The `UPDATE` runs unconditionally after `requests.post`, regardless of the provider response. If the provider returns an error, the transaction is still marked as refunded.
  Impact: Local state diverges from the payment provider — the transaction shows refunded but the money was never returned.
  Required fix: Check `result.status_code` before updating the database. Use a database transaction that can be rolled back on provider failure.

### Medium
- Amount validation uses `float` — floating-point comparison for money
  Evidence: `amount: float` and `if amount > txn["amount"]` — monetary values compared as floating-point.
  Impact: Floating-point rounding can cause incorrect comparisons (`0.1 + 0.2 != 0.3`), leading to over-refunds or false rejections in edge cases.
  Required fix: Use integer cents or `Decimal` for all monetary values.

- No structured logging on the refund path
  Evidence: The endpoint returns generic errors with no log emission. No request ID or correlation ID is present.
  Impact: When a refund fails or is disputed, there is no audit trail to reconstruct what happened.
  Required fix: Emit structured logs (transaction_id, user_id, amount, provider response, timestamp) at INFO level for successful refunds and ERROR for failures.

### Low
None.

**Verdict: FAIL**
