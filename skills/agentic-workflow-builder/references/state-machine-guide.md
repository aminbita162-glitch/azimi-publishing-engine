# State Machine Guide

Rules for defining states, transitions, and invariants in an agentic workflow. Follow these when constructing the State Machine section of the output.

## States

- Name every state with a noun phrase that describes what the system is doing, not what it is thinking: `FETCHING_DATA`, not `THINKING_ABOUT_DATA`.
- Every state must be observable from outside the agent — its entry and exit must produce a measurable side effect (log entry, metric, state change).
- Distinguish between active states (the agent is performing work) and waiting states (the agent is blocked on an external condition, including human gates).
- Waiting states must have a timeout that transitions to a failure or escalation state.
- Avoid compound states that do two things at once. If a state fetches data and writes to a database, split it into two states with a transition between them.

## Transitions

- Every transition is triggered by a condition that is checkable, not a heuristic. "API response received with status 200" is a trigger. "The model decided to proceed" is not.
- Transitions are one-directional. If a transition can go both ways, model it as two separate transitions with distinct triggers.
- Guard conditions on transitions must be side-effect-free — they read state, they do not modify it.
- If a transition depends on the output of a tool, the transition condition must reference a concrete field or property of the output, not a judgment about its quality.
- Self-transitions (retry loops) must have a bounded counter. The state machine must not cycle on the same state indefinitely.

## Invariants

- An invariant is a property that holds in every state, including failure and terminal states.
- State invariants as positive assertions: "at most one tool call in flight," not "no concurrent tool calls unless X."
- Check invariants against the failure path, not just the happy path. If an invariant can be violated during failure handling, it is not an invariant — fix the design or narrow the invariant.
- Common invariants for agentic workflows:
  - At most one tool call in flight at any time (or N, with N stated explicitly).
  - Every tool call has a bounded timeout.
  - The workflow state is persisted or recoverable from the log at every state transition.
  - No tool is invoked with inputs that have not been validated against its preconditions.
  - Human gate approval is required before any state transition that crosses a defined trust boundary.

## Terminal states

- A terminal state is one from which no transitions leave. Every path through the state machine must reach a terminal state within a bounded number of transitions.
- There must be at least one success terminal state and at least one failure terminal state. They must be distinct — a single "DONE" state that might have succeeded or failed is not acceptable.
- On entering a terminal state, all resources (connections, handles, temp files) must be released or transferred to a cleanup owner.
- Terminal states must be externally observable — an operator or caller must be able to determine which terminal state was reached and why.

## Reachability

- Every state must be reachable from the initial state. Prune any state that no transition leads to.
- Every state must have a path to at least one terminal state. If a state can only reach other non-terminal states, it is part of an unbounded loop — add a max-iteration transition to a failure state.
- The initial state must be unique and explicitly named.
