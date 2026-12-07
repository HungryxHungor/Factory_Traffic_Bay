Factory Floor Traffic & Bay Interlock System

CSI SMART TECH — Backend Developer Intern Assessment (V3)

1. Project Overview

The Factory Floor Traffic & Bay Interlock System is a backend prototype designed to manage vehicle movement through shared factory corridors and junctions.
The system is intended to coordinate four types of vehicles EMERGENCY", "TRUCK", "FORKLIFT", and "EMPLOYEE_VEHICLE" while maintaining strict traffic-safety constraints.
The primary design objective is safety before throughput. A junction must never permit conflicting traffic phases, and every transition must follow the mandatory clearance sequence.



Development Approach

This submission was developed under a constrained implementation window of approximately two hours, rather than the full 5–6 hours specified in the assessment.

I adopted a plan-driven approach to prioritize the system's safety-critical foundation before attempting broader functionality.
The intended development sequence was:

1. Identify the mandatory safety invariants and functional requirements.

2. Define the domain responsibilities and separation from the HTTP transport layer.

3. Implement and test the core safety validation logic.

4. Establish the state-transition model.

5. Extend the backend with telemetry ingestion and scheduling.

6. Add persistence, concurrency protection, controller simulation, and operational APIs.

7. Develop the operator dashboard and perform integration testing.


*Current Implementation*

The current prototype establishes a FastAPI application and a separate domain safety-validation module.

The safety validation logic checks whether incompatible traffic directions are active simultaneously.

For a production implementation, I would use a per-junction serialized command-processing model.

Each junction would have its own command queue or actor responsible for processing incoming events and state-transition requests sequentially.

This approach would help prevent concurrent requests from modifying the same junction state simultaneously.

For persistent deployments, database transactions and row-level locking could provide additional protection against concurrent updates from multiple application workers.

Current limitation: A production-grade concurrency mechanism, database locking, and multi-worker coordination have not been implemented or verified in this prototype.

Mandatory Transition Sequence

The intended transition sequence is:

GREEN → YELLOW → ALL_RED → GREEN

Phase

Intended duration

Purpose

GREEN

Scheduler-controlled

Allows the selected traffic phase to proceed.

YELLOW

5 seconds

Warns vehicles that the current phase is ending.

ALL_RED

2 seconds

Provides a clearance interval before the next phase


intended scheduler will consider:

Queue size: More waiting vehicles increase the priority of a phase.

Vehicle priority: Emergency vehicles receive the highest priority.

Waiting time: Vehicles waiting longer should receive increased priority.

Starvation protection: A phase must not be postponed indefinitely.

A possible scoring model is:

Score = (Wq × Queue Size) + (Wp × Vehicle Priority) + (Wt × Waiting Time) + (Ws × Starvation Factor)


Implementation Status & Next Steps

Current Implementation Status

Feature

Status

FastAPI application setup

Implemented

Basic health endpoint

Implemented

Separate domain safety-validation module

Implemented

Conflicting traffic-phase validation

Implemented and tested

Basic automated safety tests

Implemented — 3 tests passing

Complete timed state machine

Not verified / pending

Deterministic scheduling

Not implemented

Emergency preemption

Not implemented

Manual override arbitration

Not implemented

Idempotent telemetry ingestion

Not verified / pending

Out-of-order event handling

Not implemented

Database persistence

Not implemented

Concurrency protection

Not implemented

Controller ACK/NACK simulation

Not implemented

Immutable audit history

Not implemented

Dynamic junction management

Not implemented

React/Vue/Next.js operator dashboard

Not implemented

Concurrent stress testing

Not implemented