const url = "https://api.semui-ai.com/limited/v1/pii/mask";
const token = process.env.SEMUI_API_TOKEN;
if (!token || !/^semui-k-[A-Za-z0-9_-]{43}$/.test(token)) {
  throw new Error("Put the buyer token in SEMUI_API_TOKEN using your secret manager.");
}
const response = await fetch(url, {
  method: "POST",
  redirect: "error",
  signal: AbortSignal.timeout(15000),
  headers: {"Authorization": "Bearer " + token, "Content-Type": "application/json"},
  body: JSON.stringify({text: "これは架空の接続テストです。", mode: "label"})
});
if (response.status !== 402) {
  throw new Error("Expected HTTP 402; received " + response.status);
}
const required = response.headers.get("Payment-Required");
if (!required || JSON.parse(Buffer.from(required, "base64").toString("utf8")).resource.url !== url) {
  throw new Error("Unexpected x402 offer");
}
console.log("HTTP 402: authenticated. No payment signature sent.");
