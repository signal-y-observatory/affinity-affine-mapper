import SignalYExternal.NestedLockedBinding
import SignalYExternal.Proof011
import SignalY.AffineBackwardAlignment
import SignalY.AffineRepeatedHorizon
import SignalY.NiemeierBoundedHistory
import SignalY.NiemeierEndpointBinding
import SignalY.NiemeierSignedEndpoint
import SignalY.NiemeierWitnessHistory
import SignalY.ThreeLatticeSequence
import SignalY.WolframComparison

-- Audit the canonical declarations without re-proving them.
#print axioms SignalY.AffineBackwardAlignment.backward_alignment
#print axioms SignalY.AffineRepeatedHorizon.repeated_horizon
#print axioms SignalY.GlueAB.bounded_endpoint_history
#print axioms SignalY.GlueAB.signed64_capacity
#print axioms SignalY.GlueAB.endpoint_bound
#print axioms SignalY.GlueAB.endpoint_roundtrip
#print axioms SignalY.GlueAB.endpoint_faithful
#print axioms SignalY.GlueAB.signed_decode_encode
#print axioms SignalY.GlueAB.signed_decode_bound
#print axioms SignalY.GlueAB.signed_encode_decode
#print axioms SignalY.GlueAB.endpoint_signed_roundtrip
#print axioms SignalY.GlueAB.witness_union
#print axioms SignalY.GlueAB.packed_witness_history
#print axioms SignalY.GlueAB.recovered_index_unique
#print axioms SignalY.ThreeLatticeSequence.cycle
#print axioms SignalY.ThreeLatticeSequence.cycle_closed
#print axioms SignalY.ThreeLatticeSequence.cycle_repeat
#print axioms SignalY.WolframComparison.projected_convergence

#check SignalY.GlueAB.endpointCode
#check SignalY.GlueAB.endpointWord
#check SignalY.GlueAB.signedDecode
#check SignalY.GlueAB.witnessFiber
#check SignalY.ThreeLatticeSequence.exactStage
#check SignalY.ThreeLatticeSequence.residueStage
#print axioms ExternalAudit017.lockedNested
#print axioms ExternalAudit017.lockedNestedRecovery
#check ExternalAudit017.nestedRoot
#print axioms ExternalAudit011.invariants
#print axioms ExternalAudit011.prefix_invariants
#print axioms ExternalAudit011.locked_prefix
#print axioms ExternalAudit011.locked_aggregate
#print axioms ExternalAudit011.endpoint_pair
#print axioms ExternalAudit011.moving_endpoint_pair
#print axioms ExternalAudit011.endpoint_capacity
#print axioms ExternalAudit011.endpoint_residue
#print axioms ExternalAudit011.signed_roundtrip
#print axioms ExternalAudit011.signed_capacity
#check ExternalAudit011.compose
#check ExternalAudit011.aggregate
#check ExternalAudit011.orderedRoot
#check ExternalAudit011.endpointRoot
#check ExternalAudit011.signedEncode
#check ExternalAudit011.signedDecode
