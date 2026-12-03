# Independent planned-window context check

Date: 2026-12-04. Scope: literature/system plausibility only. No code, experiment, server, raw-data, state, or algorithm changes were made.

## Decision

The known upcoming **transmission-opportunity calendar** is not intrinsically a future oracle. It is legitimate as an explicit conditional system scope when an installed schedule is known to the decision maker and remains valid during the decision horizon. That supports retaining this assumption at Gate 1, conditionally. It does not establish that an ordinary MEC application obtains a radio calendar, that arbitrary RPC streams can control radio-service order, or that any implementation has been tested. E4 physical-radio evidence remains missing.

Separate three facts: (i) a configured attempt opportunity, (ii) successful delivery, and (iii) edge task start/finish becoming known to the sender. Knowing (i) does not reveal (ii) or (iii). In the proposed bounded model, losses must remain unrevealed beyond the finite prior; application progress ACKs may be delayed. A common calendar supplied before the run can describe an imposed schedule rather than future realized link quality. A particular pattern such as slots 0–3 followed by 7–19 remains a chosen model input, not a measured schedule validated by these sources.

## Scheduled MAC check

[RFC 7554](https://www.rfc-editor.org/rfc/rfc7554.txt), Appendix A.1–A.8, describes repeating slotframes and a node schedule specifying transmit, receive, or sleep, including neighbor and channel offset. Nodes execute installed schedules and share a synchronized slot counter. This supplies direct precedent for knowing attempt times without knowing losses. It describes dedicated and shared cells; shared-cell backoff can prevent a nominal opportunity from furnishing deterministic service. Schedule construction and maintenance are outside the underlying TSCH mechanism. Its 2.4 GHz example has 127-byte maximum-length frames taking about 4 ms, an ACK about 1 ms, and a typical 10 ms slot. These are frame-level quantities, not application-object service guarantees.

[RFC 8180](https://www.rfc-editor.org/rfc/rfc8180.txt), Sections 4.1–4.3 and 4.5.2, gives a concrete minimal arrangement: a tunable slotframe, one advertised shared active cell, and other cells unscheduled. Beacon information lets joining nodes learn the initial schedule. Missing requested link ACKs trigger backoff; the recommended limit is three retransmissions, four attempts total. Thus calendar knowledge coexists with uncertain outcomes. This minimal bootstrap arrangement is not evidence for an application having a private uplink window.

[RFC 9033](https://www.rfc-editor.org/rfc/rfc9033.txt), Sections 1 and 5, specifies distributed schedule management with 6P: adding/deleting cells as traffic changes, switching parents, and relocating cells under schedule collisions. Its cell counters explicitly distinguish a send attempt from receipt of its ACK. Hence a frozen calendar requires a bounded horizon or a model of updates. Mature traffic-aware radio scheduling already exists; invoking it is context, not a novelty certificate for the proposed research.

## Cellular configured-grant check

The official [ETSI TS 138 321 V16.16.0 / 3GPP TS 38.321](https://www.etsi.org/deliver/etsi_ts/138300_138399/138321/16.16.00_60/ts_138321v161600p.pdf), Section 5.8.2, printed pages 66–68, defines Type 1 configured uplink grants supplied through RRC and Type 2 grants activated/deactivated through control signaling. Periodicity and time offset determine recurring opportunities; release clears grants. Retransmissions have separate rules. This is a second primary example of advance MAC-level opportunity information. “Upper layers” in this MAC specification does not establish a commodity application/socket API exposing future grants. No such API, deployment, or population was verified here.

## Nearby edge/IoT paper check

Leppänen and Riekki, [Energy efficient opportunistic edge computing for the Internet of Things (2019)](https://journals.sagepub.com/doi/full/10.3233/WEB-190414), Sections 5–7, is a relevant but nonidentical primary context. It uses mobile agents across constrained WSN devices and smartphone gateways. The paper reports Arduino/XBee communication power measurements, then larger simulations informed by measured parameters. The simulated 50% transceiver duty cycle uses 5 s sleeping followed by 5 s reconnecting, producing a 10 s upload interval. Agents also control transceiver duty cycling. Crucially, it states that large payloads require multiple XBee message transmissions. This supports the plausibility of controlled duty cycling in edge applications, while reinforcing serialization costs. It does not validate the present recovery scheduler, two-workflow model, exact-known radio windows, or six-packet workload. Its processing/data-reduction design differs from input/recovery chunk competition at a fixed edge CPU.

Palattella et al., [On Optimal Scheduling in Duty-Cycled IoT Industrial Applications using IEEE 802.15.4e TSCH (2013)](https://orbilu.uni.lu/handle/10993/10047), is a relevant established scheduling-literature pointer. The institutional repository record confirms authors, title, venue, pages and DOI, but its postprint requires requesting a copy. No full-text claims from it are relied upon. Search also located “An Asynchronous Data Transmission Policy for Task Offloading in Edge-Computing Enabled Ultra-Dense IoT”; the publisher page could not be opened. Its search snippet is insufficient evidence for exact assumptions or nearest-prior-work conclusions. A targeted search did not verify an exact duty-cycled workflow/recovery counterpart; absence of a verified counterpart is not evidence of novelty or absence.

## Application observability and control check

The inspected standards establish that participating MAC entities can hold or derive schedules. They do **not** establish the additional end-to-end contract needed here. The following are model/implementation assumptions, not verified deployment facts:

1. The sender's scheduling component receives the relevant installed opportunity calendar and its validity horizon, with the same information supplied to all compared policies.
2. It can choose which eligible workflow chunk enters the service opportunity. Ordinary enqueueing alone is insufficient if lower-layer buffering, in-order transport, retransmission or packet multiplexing decides actual service order.
3. The mapping from application chunk to bytes, frames, attempts and ticks is explicit. One tick can represent one frame-sized service attempt; for an aggregate block it must incorporate all serialization and fragmentation work. A 127-byte MAC frame does not have 127 bytes of application payload after headers/security.
4. Application CPU-start/finish acknowledgments are distinct from prompt link ACKs; their delays, missing messages and stale information must be represented rather than silently replaced by true edge state.
5. The fixed edge CPU, two workflows, finite loss prior, and object sizes (3,1,1,1), totaling six packet units, are abstract toy assumptions. These sources provide no basis to label them real IoT data, representative image-MEC inputs, or a deployment workload distribution.

## Bounded PC model and counterconditions

A custom sender/receiver protocol over UDP or explicitly controlled streams on ordinary PCs, with a supplied wake/service calendar and simulated slots, is a reasonable **bounded model implementation** in principle. This is an engineering inference, not a tested implementation. It would demonstrate behavior under the imposed service contract; it would not demonstrate TSCH/NR conformance, actual radio wakeups, energy savings, or availability of production modem APIs. An unmodified reliable ordered stream can hide packet recovery and constrain chunk reordering, so its application-level semantics require explicit accounting.

The fixed-calendar claim becomes unsupported when future connectivity comes from unknown mobile/opportunistic contacts, when the calendar is unavailable at the application, or when grant release, parent change, shared-cell contention, scanning, clock/scheduling jitter, or queue contention changes realized service. Loss correlation/channel changes and delayed or lost ACKs can also invalidate a fixed finite-prior belief. Application timing jitter can invalidate exact CPU-progress expectations even when attempt times are known. These are limitations of the stipulated scope, not reasons to reinterpret an installed calendar as guaranteed successful delivery.

## Access and reading tiers

All technical evidence above uses primary sources. RFC Editor official HTML/text was opened and relevant sections read: RFC 7554 Appendix A and scheduling context; RFC 8180 Section 4; RFC 9033 introduction and Section 5. The official ETSI PDF was opened and its extracted text for Section 5.8.2 read; it was not visually rendered or audited as a complete standard. The 2019 paper's publisher full HTML was accessible; relevant architecture/evaluation/discussion passages were read, not its full bibliography or all figures. The 2013 institutional record was read at metadata tier only. The asynchronous-offloading candidate was search-snippet tier with failed publisher access and contributes no technical support. No physical devices, APIs, deployments, populations, or workload traces were inspected.

## Gate 1 implication

Known windows alone are not fatal at Gate 1 if the study states a scheduled-service system contract, distinguishes opportunity from outcome, and labels all additional application-control assumptions. The sources support existence and plausibility of such a conditional context. They do not close application integration, workload realism, physical-radio evidence, novelty, scale, or the proposed mechanism's performance gates. No positive new cases or algorithm changes are proposed by this review.
