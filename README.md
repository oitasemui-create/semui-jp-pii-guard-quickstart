# SEMUI JP PII Guard public quickstart

Review-assisted masking for Japanese-language text. This quickstart checks the buyer token without authorizing or paying for a request.

## Request and redeem an invitation

Use the [evaluation page](https://api.semui-ai.com/jp-pii-guard/en/) to request access. Approved evaluators receive an individual, one-time invite valid for seven days. Redeem it at the invite portal provided in your private invitation. The page displays the resulting token once. Store it in your secret manager. Issuing a token is free.

## Check authentication without payment

Use Python 3.10+ with the standard library.

```sh
python unsigned_check.py
```

The program prompts for your token without displaying it and sends this fully synthetic payload to `POST https://api.semui-ai.com/limited/v1/pii/mask`.

```json
{"text":"これは架空の接続テストです。","mode":"label"}
```

**HTTP 402 is the expected result.** It confirms that the buyer token was accepted and returns the payment requirements. No wallet or payment signature is used. Stop here when testing connectivity. HTTP 401 indicates that the buyer token should be checked for format, expiry, or revocation.

A Node.js 20+ example is also available. Inject `SEMUI_API_TOKEN` from your secret manager before running `node unsigned-check.mjs`. Keep tokens out of commands, files, screenshots, and issue reports. The examples reject redirects.

## Evaluate and integrate

Use fully synthetic Japanese text during evaluation. The supported mode is `label` and the limit is 20,000 characters. Review `review_required` before downstream use, and treat `external_transfer_cleared=false` as external sharing not authorized. Processing failures return a non-chargeable 503. See the [buyer guide](BUYER_GUIDE.md) and [OpenAPI](https://api.semui-ai.com/limited/onboarding/openapi.json).

For separately approved paid usage, use an x402 v2 client and inspect the offer before signing. Keep billing disabled during tests. [Coinbase x402 documentation](https://docs.cdp.coinbase.com/x402/welcome)
