# Subject: Your SEMUI JP PII Guard invitation

SEMUI JP PII Guard helps teams mask personal information in Japanese-language text and route uncertain results to a reviewer.

1. Redeem your one-time invitation at the [token portal](https://api.semui-ai.com/limited/onboarding). The invitation expires **[date and time, UTC]**. Store the API token in your secret manager when it appears. The token remains valid for 30 days from issuance. Redemption and issuance do not create a charge.
2. Send a JSON POST request to `https://api.semui-ai.com/limited/v1/pii/mask` with `Authorization: Bearer <API_TOKEN>` and `Content-Type: application/json`. Use `{"text":"これは架空の接続テストです。","mode":"label"}` for your first request. The limit is 20,000 characters, and this release is qualified for Japanese-language text. [OpenAPI](https://api.semui-ai.com/limited/onboarding/openapi.json)
3. For a no-charge connection check, send a synthetic input without configuring a wallet or payment signature. **HTTP 402** and its payment requirements show that token authentication succeeded. Stop there during the connection check.
4. For paid usage you explicitly approve, use an x402 v2 client. Check the URL, Base Mainnet, USDC, and the offered price, currently **0.01 USDC per mask call**. Have the client send the same request with both the buyer token and the payment signature. The service returns the result once it has processed the request and confirmed payment. [Coinbase x402 documentation](https://docs.cdp.coinbase.com/x402/welcome)

An invalid, expired, or revoked token returns 401. If processing fails and returns 503, no payment is collected for that processing failure. For a pending or uncertain response, check its status before authorizing a new payment. Route `review_required=true` to a reviewer. A value of `external_transfer_cleared=false` does not authorize onward disclosure.

Contact oitasemui@gmail.com for access or integration questions. Keep customer data, tokens, and wallet secrets out of email.
