# Nomad integration notes for Firefox

**Status: documentation only. No Firefox networking or rendering code has been modified for Nomad yet.**

This fork is reserved for Firefox-specific integration work once the shared Nomad client and testnet have transport behavior worth integrating.

## Responsibility boundary

Privacy-sensitive policy should stay in the shared Nomad components rather than being reimplemented inside Gecko. The Firefox-specific layer should eventually do two things only:

1. translate browser navigation/resource events into the shared Nomad client API;
2. deliver already reconstructed and verified resources back to Gecko.

The shared components currently include `Nomad-browser`, `nomad-selection-firewall`, `nomad-local-reconstruction`, `nomad-semantic-basins` and `nomad-constant-rate-fabric`.

## Work that must be demonstrated before this fork is useful

- identify the correct Necko interception boundary for top-level and subresource requests;
- build a deterministic no-network backend first;
- establish tests showing that a Nomad browsing context cannot fall through to ordinary DNS/TCP/UDP/WebRTC paths;
- audit speculative loading, service workers, caches, telemetry, crash reporting and extensions for side-channel network activity;
- only then bridge Firefox to the shared Nomad client/testnet.

The phrase “cannot fall through” is a future test requirement, not a property implemented by this commit.

### The audit, as a checked list rather than a paragraph

`tools/nomad/egress-inventory.json` enumerates thirty-one network-capable
surfaces in this tree: what each one is, and what the integration owes it. It
answers the first item above — `netwerk/base/nsIProtocolHandler.idl` is the
interception boundary — and turns the fourth into something a person can work
through.

`tools/nomad/verify-egress-inventory.py` checks every anchor still exists in
this checkout. That is deliberately all it checks: it proves nothing about the
browser's behaviour, only that the list still describes this source tree. An
engine tree moves — the first draft of the inventory listed
`nsINetworkPredictor.idl`, which Gecko has since removed — and a checklist whose
anchors have quietly rotted is worse than none, because it reads as coverage.

The surfaces worth reading first are the ones that are not browsing features:
speculative connect and DNS prefetch fire on hover and on parse rather than on
navigation, DNS-over-HTTPS is a lookup that a DNS capture would not see, captive
portal detection probes on a timer, and OCSP fetching reveals which certificate
and therefore which site. Each is listed with the reason it is easy to miss.

## Security status

This fork currently adds no anonymity property. Browser integration is part of the security boundary and requires its own tests and review before any deployment claim.