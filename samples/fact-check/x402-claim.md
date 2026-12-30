# Fact-check sample: x402 and HTTP 402

**Claim checked:** "x402 is an open standard for internet-native payments built around the HTTP 402 Payment Required status code."

**Verdict: Supported.**

## What the sources say

- The official x402 documentation opens by calling x402 "the open payment standard that enables services to charge for access to their APIs and content directly over HTTP." It says x402 "is built around the HTTP `402 Payment Required` status code" and describes a server answering a request with `402 Payment Required` and payment instructions when payment is required. Source: https://docs.x402.org/introduction (accessed 2026-12-30).
- The project's official README describes x402 as "an open standard for internet native payments" that "aims to support all networks (both crypto & fiat) and forms of value (stablecoins, tokens, fiat)." Source: https://github.com/x402-foundation/x402 (README, accessed 2026-12-30).

## Confidence

**High** for the two parts of the claim: x402 is presented as an open standard, and HTTP 402 is its core request/payment flow. The documentation also describes optional payment schemes, facilitators and supported networks; "built around HTTP 402" does not mean one implementation, one chain or one token.

## What these two sources do not establish

- Which chains, tokens and facilitators are supported in production on a particular date.
- The fees, finality or settlement latency of a specific deployment.

**Sample note:** This is a work sample, not paid client work. It covers one claim with two public sources, a short verdict and a confidence statement.
