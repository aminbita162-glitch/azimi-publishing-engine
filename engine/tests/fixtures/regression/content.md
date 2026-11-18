# Introduction {#ch-intro}

## Overview {#sec-overview}

A system may experience a failure during normal operation. When one outage
triggers another, the result is a cascading failure. An approval checkpoint
prevents untested changes from reaching the production environment. Each
barrier in the pipeline adds a layer of protection against undetected defects.

Failure is a normal aspect of engineering practice. Systems degrade, components
wear out, and unexpected interactions surface under load. A cascading failure
is particularly dangerous because each breakdown amplifies the next, and the
safeguard that should stop it may itself be overwhelmed. Redundancy and
monitoring together reduce the chance that a single fault becomes a
cascading failure.

- Redundancy prevents a single fault from stopping the entire system
- Monitoring detects a breakdown before it cascades through dependent services
- Testing validates the approval checkpoint before any change reaches production
- Recovery procedures restore service after an incident is detected and isolated

The design of a reliable system starts from the assumption that degradation
will happen. The question is not whether a fault occurs but how the system
responds when it does. A well-designed safeguard catches errors early, before
they propagate. A poorly designed one may itself become a source of trouble if
it blocks legitimate changes or allows too many risky ones through at once.

## Components {#sec-components}

| Component | Purpose |
|:----------|:--------|
| Monitor | Detects a fault before it cascades |
| Checkpoint | Blocks untested changes from production |
| Recovery | Restores service after an incident is isolated |
| Alert | Notifies operators when a safeguard fails |

Each component plays a specific role in the reliability chain. The monitor
watches for signs of trouble and reports them to the checkpoint. The
checkpoint decides whether a change is safe to proceed or whether it must be
held back. Recovery takes over when an incident has already happened, restoring
the system to a known good state. The alert mechanism ensures that operators
are aware of any problem the safeguard could not prevent.

A cascading failure can bypass the checkpoint if dependencies are not mapped
correctly. For example, if two services share a database and one fails, the
other may also fail unless the checkpoint has been configured to isolate them.
The monitor should detect the first fault and trigger the safeguard before the
second service is affected. This is why mapping dependencies is a critical part
of reliability engineering.

# Principles {#ch-principles}

## Resilience {#sec-resilience}

Resilience is the ability of a system to continue operating despite a fault
in one or more of its components. A resilient system does not prevent every
breakdown; instead, it contains each incident so that the overall system keeps
functioning. The approval checkpoint is one mechanism for containment, but
resilience also requires redundancy, monitoring, and recovery procedures that
work together.

A fault in one layer should not cascade into other layers. This principle
guides the design of every safeguard and every monitoring rule. When a
cascading failure does occur, the post-incident review should examine whether
the checkpoint was bypassed, whether the monitor missed the signal, or whether
the recovery procedure was too slow. Each review improves the next iteration of
the system.

- Isolate each incident to prevent it from cascading
- Monitor every safeguard to ensure it is functioning correctly
- Test recovery procedures regularly so they work under stress
- Document every outage and its root cause for future reference

The relationship between a fault and its cascading effects is not always
obvious. A small defect in a minor component can trigger a cascading failure
that affects the entire system if the dependencies are tightly coupled. The
checkpoint that controls changes to shared resources must account for these
dependencies, or a single change can introduce a fault that cascades across
multiple services.

## Circuit Breaker {#sec-circuit-breaker}

A circuit breaker is a resilience pattern that stops cascading failures by
opening when the downstream service is unhealthy. When the number of errors
exceeds a threshold, the breaker trips and subsequent calls return immediately
without waiting for a timeout. After a cool-down period, a probe request tests
whether the downstream service has recovered. If the probe succeeds, the
breaker closes and normal traffic resumes.

~~~python
class CircuitBreaker:
    def __init__(self, threshold, cool_down):
        self.threshold = threshold
        self.cool_down = cool_down
        self.failures = 0
        self.open_until = 0

    def allow(self, now):
        if self.open_until <= now:
            return True
        return False

    def record(self, ok, now):
        if ok:
            self.failures = max(0, self.failures - 1)
        else:
            self.failures += 1
            if self.failures >= self.threshold:
                self.open_until = now + self.cool_down
~~~

The breaker protects the caller by failing fast instead of accumulating
timeouts. It protects the downstream by reducing load when the downstream is
struggling. Together with bulkhead isolation, which limits the number of
concurrent calls to any single dependency, the circuit breaker prevents one
slow service from exhausting the thread pool and taking down the entire
system.

~~~diagram
type: flow
id: fig-circuit-breaker
caption: Circuit breaker state transitions
node caller: Caller | actor
node breaker: Breaker | decision
node service: Downstream | process
edge caller -> breaker: request
edge breaker -> service: forward when closed
edge breaker -> caller: reject when open
~~~

## Conclusion {#sec-conclusion}

Reliability is not the absence of failure but the ability to handle it
gracefully. A cascading failure tests the limits of every safeguard and every
recovery procedure. By understanding how a fault propagates and how a
checkpoint can contain it, engineers build systems that remain stable even
under adverse conditions. The key is to treat each incident as an opportunity
to learn and to strengthen the system against the next one.

GLOSSARY: cascading failure | A failure that triggers further failures
GLOSSARY: failure | The inability of a system to continue operating
GLOSSARY: checkpoint | A barrier that blocks untested changes from reaching production
GLOSSARY: safeguard | A protective mechanism that catches errors before they propagate
