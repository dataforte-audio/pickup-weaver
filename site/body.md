A guitar's pickup is a resonant electrical network, and most of what makes one
pickup sound like itself is that network interacting with the cable, the pots
and the amplifier's input. Pickup Weaver models the network rather than the
tone: you choose a source pickup and a target pickup, and it rewrites the
signal so the source behaves as the target.

The model covers the pickup's resonance, its load and the cable capacitance,
plus a hollow-body resonance and a passive tone pot, because those are what
change when a guitarist changes instrument rather than pickup. Twenty-nine
factory pickups across four families (humbucker, single coil, bright single
coil and piezo) are measured models; the Custom model has two axes you can
drag, so a pickup that is not in the list can still be dialled in.

The morph between source and target is continuous rather than a preset switch,
which makes it usable while playing. MIX, GAIN and BRIGHTNESS trim the result,
and the hollow-body section has its own mix, thickness and phase controls.

## Implementation

The DSP is a framework-neutral C++17 core with SIMD (SSE2, AVX dispatch and
NEON), and the plugin is a DPF wrapper with a NanoVG editor and a modgui. The
test suite renders fixed scenarios through CLAP and LV2 at two block sizes and
requires bit-identity with the standalone core, so the plugin cannot drift from
the model it claims to run.

## Deviations

The factory pickups are measured models rather than exhaustive ones, and the
hollow-body and tone-pot parameters are estimates fitted to recorded material
rather than traced component values. The README documents the measurement
method.
