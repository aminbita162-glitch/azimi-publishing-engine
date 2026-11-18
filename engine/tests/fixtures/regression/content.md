# Introduction {#ch-intro}

## Overview {#sec-overview}

A system may experience a failure during normal operation. When one failure
triggers another, the result is a cascading failure. An approval gate prevents
untested changes from reaching the production environment. Each gate in the
pipeline adds a layer of protection against undetected defects.

Failure is a normal part of engineering practice. The word failure appears in
lowercase in the middle of this sentence, and Failure appears capitalized at
the start of the previous one. A cascading failure is particularly dangerous
because each failure amplifies the next, and the gate that should stop it may
itself be overwhelmed. Redundancy and monitoring together reduce the chance
that a single failure becomes a cascading failure.

- Redundancy prevents a single failure from stopping the entire system
- Monitoring detects a failure before it cascades through dependent services
- Testing validates the approval gate before any change reaches production
- Recovery procedures restore service after a failure is detected and isolated

The design of a reliable system starts from the assumption that a failure will
happen. The question is not whether a failure occurs but how the system responds
when it does. A well-designed approval gate catches errors early, before they
propagate. A poorly designed gate may itself become a source of failure if it
blocks legitimate changes or allows too many risky ones through at once.

## Components {#sec-components}

| Component | Purpose |
|:----------|:--------|
| Monitor | Detects a failure before it cascades |
| Gate | Blocks untested changes from production |
| Recovery | Restores service after a failure is isolated |
| Alert | Notifies operators when a gate fails |

Each component plays a specific role in the reliability chain. The monitor
watches for signs of a failure and reports them to the gate. The gate decides
whether a change is safe to proceed or whether it must be held back. Recovery
takes over when a failure has already happened, restoring the system to a known
good state. The alert mechanism ensures that operators are aware of any failure
the gate could not prevent.

A cascading failure can bypass the gate if the dependencies are not mapped
correctly. For example, if two services share a database and one fails, the
other may also fail unless the gate has been configured to isolate them. The
monitor should detect the first failure and trigger the gate before the second
service is affected. This is why mapping dependencies is a critical part of
reliability engineering.

# Principles {#ch-principles}

## Resilience {#sec-resilience}

Resilience is the ability of a system to continue operating despite a failure
in one or more of its components. A resilient system does not prevent every
failure; instead, it contains each failure so that the overall system keeps
functioning. The approval gate is one mechanism for containment, but resilience
also requires redundancy, monitoring, and recovery procedures that work
together.

A failure in one layer should not cascade into other layers. This principle
guides the design of every gate and every monitoring rule. When a cascading
failure does occur, the post-incident review should examine whether the gate
was bypassed, whether the monitor missed the signal, or whether the recovery
procedure was too slow. Each review improves the next iteration of the system.

- Isolate each failure to prevent it from cascading
- Monitor every gate to ensure it is functioning correctly
- Test recovery procedures regularly so they work under stress
- Document every failure and its root cause for future reference

The relationship between a failure and its cascading effects is not always
obvious. A small failure in a minor component can trigger a cascading failure
that affects the entire system if the dependencies are tightly coupled. The
gate that controls changes to shared resources must account for these
dependencies, or a single change can introduce a failure that cascades across
multiple services.

## Conclusion {#sec-conclusion}

Reliability is not the absence of failure but the ability to handle failure
gracefully. A cascading failure tests the limits of every gate and every
recovery procedure. By understanding how a failure propagates and how the gate
can contain it, engineers build systems that remain stable even under adverse
conditions. The key is to treat each failure as an opportunity to learn and to
strengthen the system against the next one.

GLOSSARY: cascading failure | A failure that triggers further failures
GLOSSARY: failure | The inability of a system to continue operating
GLOSSARY: approval gate | A checkpoint that blocks untested changes
GLOSSARY: gate | A controlled entry point for changes
