# Architecture

## Scope

A Python starter that turns explicitly supplied vibration and temperature readings into an explainable risk score. It uses no trained model and makes no maintenance decisions.

## Design

The starter keeps its domain logic in a small library package and exposes a deterministic command-line example. Inputs and validation are explicit; no external services or credentials are required.

## Production considerations

Before adapting this prototype for production, define persistence, authentication, observability, operational limits, threat model, and integration tests for the target environment.
