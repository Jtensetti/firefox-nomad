# Nomad integration notes for Firefox

**Status: documentation only. No Firefox networking or rendering code has been modified for Nomad yet.**

The shared v0.1 browser-core contract now exists in `Jtensetti/Nomad-browser` at release-candidate commit `7f4e82c95e7c3457b23b168e00e7d2c5f104464e`. It provides:

- an immutable cache that accepts only exactly verified Nomad objects;
- a canonical signed bundle mapping renderer paths and MIME types to object hashes;
- a GET/HEAD adapter with no resolver, socket, HTTP client or network fallback;
- a non-configurable egress policy covering DNS, TCP, UDP, HTTP, WebSocket, WebRTC, speculative loads, service workers, extensions, telemetry, crash reporting and Safe Browsing.

**This Firefox fork does not call or enforce that contract.** The core API being available is not Firefox isolation.

## Firefox responsibility boundary

The Gecko-specific layer must:

1. create a separately identifiable Nomad browsing context and process/storage boundary;
2. translate top-level and subresource loads into the shared verified-local adapter;
3. call the deny policy before scheme dispatch and at every lower Necko/socket capability;
4. deliver only adapter-returned, bundle-bound bytes and MIME types to Gecko;
5. fail closed—never retry through an ordinary channel.

Private query, basin, candidate and reconstruction state must not be passed to Necko or the public network planner.

## Required implementation checkpoints

- identify and document the correct Necko interception boundaries;
- implement a `nomad:` protocol handler backed only by the shared adapter;
- isolate cookies, cache, history, permissions, credentials and service workers from ordinary profiles;
- disable or gate DNS, TCP, UDP, HTTP/3, WebSocket, WebRTC, speculative connections, predictor/prefetch, captive-portal checks, extension networking, telemetry, crash upload and Safe Browsing networking;
- add negative browser tests for top-level loads, subresources, workers, redirects, CSP reports, WebRTC, extensions and background services;
- run packet/DNS capture while those operations are attempted and require zero egress;
- test idle and private-query worlds under the same public Nomad traffic class;
- obtain browser-security review before any deployment claim.

## Completion gate

This fork remains outside the Nomad v0.1 research-reference Definition of Done. It becomes a release candidate only when engine code and packet-level negative tests—not documentation—demonstrate that a Nomad context cannot reach ordinary networking.

## Security status

This fork currently adds no anonymity or endpoint-isolation property.
