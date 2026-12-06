"""UNEXECUTED strict buffer-check refactoring proposal, not a new algorithm.

Only override _buffers. Physics/events/work/clock/network/observations/action
rules and every other invariant remain inherited. No import-time execution.
Promote to live source only after independent review and paid equivalence runs.
No lazy-path generator or private config format change is included here.
"""
from simulator.v6_env import V6Stepper

class V7BufferAggregatedStepper(V6Stepper):
    """Same normative buffer sums, one pass over jobs and reservations.

    Supports well-formed inherited Kernel states (integer user/destination IDs;
    nonnegative integer byte sizes) with the same comparisons and totals.
    Aggregation preserves per-bucket iteration/addition order and integer zeros.
    Fresh totals on every call: no mutable cached counters to drift or clone.
    """
    def _buffers(self):
        b=self.cfg['buffers']
        device_input={u:0 for u in range(self.users)}
        device_result={u:0 for u in range(self.users)}
        edge_input={d:0 for d in range(1,len(self.cfg['edges'])+1)}
        edge_result={d:0 for d in range(1,len(self.cfg['edges'])+1)}
        gateway_input=0
        gateway_result=0
        # Original assertions filter by each user's/edge's matching ID. Keep
        # that domain: this refactor does not add an unrelated new state rule.
        for j in self.jobs.values():
            owner=j['owner'];user=j['user'];destination=j['destination']
            if owner=='device_input' and user in device_input:
                device_input[user]+=j['input_bytes']
            if owner=='device_result' and user in device_result:
                device_result[user]+=j['result_bytes']
            if owner=='gateway_result':
                gateway_result+=j['result_bytes']
            if owner=='edge_result' and destination in edge_result:
                edge_result[destination]+=j['result_bytes']
        for r in self.reservations.values():
            gateway_input+=r['gateway_input']
            destination=r['destination']
            if destination in edge_input:
                edge_input[destination]+=r['edge_input']
        # Preserve ALL original capacity assertions, with original order.
        for user in range(self.users):
            assert device_input[user]<=b['device_input_bytes']
            assert device_result[user]<=b['device_result_bytes']
        assert gateway_input<=b['gateway_input_bytes']
        assert gateway_result<=b['gateway_output_bytes']
        for destination in range(1,len(self.cfg['edges'])+1):
            assert edge_input[destination]<=b['edge_input_bytes']
            assert edge_result[destination]<=b['edge_result_bytes']
