# Nomad integration contract for Firefox

This repository is the Firefox-specific adapter layer for the Nomad research architecture.

## Hard boundary

Privacy-critical policy must live outside Gecko in the shared Nomad modules, primarily:

- `Nomad-browser`
- `nomad-selection-firewall`
- `nomad-local-reconstruction`
- `nomad-semantic-basins`
- `nomad-constant-rate-fabric`

Firefox-specific code should translate browser events into the shared core and present verified reconstructed resources back to Gecko. It must not implement a second independent selection or traffic-shaping policy.

## Integration goals

1. Create a Nomad network backend that can replace ordinary fetch/navigation for a Nomad browsing context.
2. Prevent direct TCP/UDP/DNS/WebRTC escape paths from that context.
3. Feed only already-reconstructed and cryptographically verified objects into the rendering engine.
4. Preserve the Selection Firewall invariant: local search, reading and reconstruction state must not change externally observable emission planning.
5. Isolate storage, service workers, caches, telemetry, crash reporting and extensions so they cannot create identity/content linkage.

## Initial patch order

1. Identify Necko interception point for top-level and subresource requests.
2. Build a no-network test backend returning deterministic local resources.
3. Add a bridge to the shared Nomad browser core.
4. Add tests proving Nomad contexts cannot perform ordinary DNS/TCP/WebRTC requests.
5. Only then connect the bridge to the Nomad testnet.

## Security status

No claim of production anonymity is made by this repository. Browser integration must be treated as part of the protocol security boundary and independently reviewed before deployment.
