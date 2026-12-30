# x402 in Practice: How an AI Agent Pays for an HTTP Service

x402 is an open standard for internet-native payments. Its central idea is to use the HTTP 402 Payment Required status so a resource can quote a price in the same request/response flow as the resource itself (https://github.com/coinbase/x402).

In the flow described by the x402 README, a client requests a resource. The resource server answers with 402 and a `PaymentRequired` object in the `PAYMENT-REQUIRED` header. The client selects one of the `PaymentRequirements` and sends a `PaymentPayload` in the `PAYMENT-SIGNATURE` header. The server verifies the payload, either locally or through a facilitator's `/verify` endpoint. If valid, the server performs the work. It then settles directly on a blockchain or through a facilitator's `/settle` endpoint and returns 200 with a `PAYMENT-RESPONSE` header (same source).

The `scheme` field controls how value moves. The README lists `exact` (a specific amount), `upto` (a cap, with the seller settling the actual usage), and `batch-settlement` (EVM escrow and off-chain vouchers, allowing many small charges to be redeemed in batches). The `network` field identifies the chain; x402 explicitly supports multiple networks and tokens, with separate scheme/network implementations (same source; documentation: https://docs.x402.org/).

For an AI agent, the practical advantage is that the client signs a payment payload and the resource server verifies it without the client opening an account with that server. The README's principles also say the client and server should not need to think about gas or RPC; those details belong to the facilitator. For a seller, verifying the payload before doing the work prevents an unpaid call.

Two cautions matter in production. First, the public x402.org facilitator should not be assumed to be the default production path for mainnet EVM routes. Teams should choose a production facilitator, self-facilitate, or use another supported model (same source). Second, the client still needs a funded wallet and a compatible signer, and the server must choose a supported scheme/network pair.

**Confidence:** High on the protocol flow and the names of the schemes, which come from the official README. Medium on the exact production facilitator and network support on any given date. **Open questions:** which facilitators support the buyer's asset and chain today; what finality and dispute terms apply; and what fee and settlement latency the chosen scheme adds.

Sources: https://github.com/coinbase/x402 and https://docs.x402.org/ (accessed 2026-12-30).
