# Changelog

## [Unreleased]

## [5.0.6] - 2026-12-19

### Fixed

- Zones 10–16 are no longer replaced by a schedule whose id ends in the same two characters. Discovery removes that schedule node and adds the zone. The schedule is added at a different address. Restart the node server or run Discover, then update any programs that pointed at the old schedule address.
- A failed Rachio device response no longer replaces the saved controller data for an hour. The plugin keeps the last good data and retries in about a minute.
- Zone and schedule lookup errors are logged with the actual error instead of a logging traceback.

## [5.0.5] - 2026-11-14

### Fixed

- Register with the ISY portal on every startup so Rachio webhook events are delivered on eisy-ui. PG3 could keep delivering events from a registration left by an earlier run.

## [5.0.4]

Prior release notes are in [README.md](README.md).
