# TV broadcast mix differs from Main LR

**Status:** Investigating  
**Logged:** 2026-12-18  
**Source:** User-provided Gemini troubleshooting notes and an operator report.

## Issue and goal

The concern is that the SQ-6 TV feed sounds different from Main LR even when fader levels and FX sends appear similar. Establish a baseline against the **Main LR console signal**, then reduce or remove the audience and pipe organ mics from the TV feed if desired. The sound in the sanctuary also includes stage volume and room acoustics, so a matching electrical signal can still sound different on TV.

**Operator report:** The difference between Main LR and the TV mix is audible in headphones plugged into the SQ-6. The operator confirms TV is **Aux 9**, selected by the **first Mix Select button in the third group of four**. Most TV sends are reported to be post-fade. In the TV room, the ME-1 uses the SQ TV mix as its only selected source, and the broadcast takes its feed from the ME-1.

**Photo evidence:** In the photographed `FBC 10:30` scene, [Strip Assign](../pictures/console/sq-6-strip-assign-inputs-33-40.jpg) shows `TV` as **Aux 9** on strip 20. The [console surface](../pictures/console/sq-6-surface-and-mix-labels.jpg) marks Mix Select 9 `TV`.

**Signal path:** SQ-6 TV mix (Aux 9) → SQ **I/O → ME** patch → TV-room ME-1 → ME-1 analog output → broadcast audio input. See the [equipment inventory](../docs/equipment.md#output-paths-and-open-cable-traces) for open cable traces.

**Unknowns:** Which ME slot or stereo pair carries Aux 9? Does the broadcast cable use **Mono Out** or **Phones**, and what input does it land on? Is the signal stereo or mono at the SQ and at the encoder? Which sends are pre-fade, and are they intentional? What sounds off (thin tone, missing reverb, wrong balance), and when does it happen? Record the show, scene, firmware version, affected channels, and output patch at the next check.

**Next check:** Use **PAFL** on the Main LR and TV masters one at a time, with other PAFL selections cleared. Use the same **Output AFL** setting for both and compare at matched listening levels. Identify one clear difference (for example, a vocal level, tone, or missing reverb). Then check **Routing → Aux Snd → Channel Source** and that channel’s TV assignment, send level, pan, and pre/post setting. If reverb is missing, start with the FX return. Leave pre-fade exceptions in place until their purpose is known.

## Troubleshooting sequence

Run these checks during rehearsal or off-air. Save the current show before changing routing or scenes, and note how to restore it.

1. **Confirm the difference at the SQ.** Select the suspected TV mix master with **Sel** and open **Routing**. **Aux Snd** confirms the selected bus is an Aux. Compare the two masters over PAFL as described above. If the difference persists, continue with the SQ routing and processing checks below. Once the console mix is understood, verify **I/O → ME** sends the intended bus and, for stereo, both sides as a linked pair. Then compare the ME-1 output and broadcast return.
2. **Establish the baseline for the actual bus type.**
   - **Aux:** For a baseline that follows Main LR channel fader moves, match channel assignments and stereo pan, set the relevant sends to **Post-Fade**, and start those sends at **0 dB**. Unity is the starting point because the Main LR channel fader is already in the post-fade signal path; copying its dB value into the Aux send can apply the same offset again. Verify group routing so a source doesn't reach TV both directly and through a group. The Gemini notes suggest **Copy + LR Mix → Paste + TV Mix**; the SQ guide describes mix copy/paste generally, so verify LR-to-TV compatibility and exactly what transfers in a saved test scene before relying on it.
   - **Group:** Check membership and follow the group to the patched TV output. Group assignments don't provide the independent per-channel send levels of an Aux.
   - **Matrix:** For a direct LR reference, feed the Matrix from Main LR alone and confirm whether its send follows the LR master. A Matrix fed only by LR can't remove audience or organ mics that are already in LR.
3. **Check the Aux source and FX returns.** In **Routing → Aux Snd**, check **Channel Source** separately from each send's **Pre/Post** setting. Use the latest available tap (labeled **Post Delay/AMM** in the current guide) to include all channel processing for the baseline. **Post Preamp** bypasses channel EQ and compression; **Post EQ** includes EQ but excludes compression. Verify the FX **returns** are assigned to TV and that their level and pan match the intended baseline; for a post-fade Aux, start at unity for returns present in LR.
4. **Test DCAs and mutes.** With a steady source, move its assigned DCA and compare LR and TV. A post-fade Aux send should follow the DCA fader; a pre-fade send should not. Check assignments in **Routing → DCA/Mute Groups**, then test the DCA mute and Mute Group separately on the actual TV feed. Record which channels respond, including any FX returns that remain audible.
5. **Compare bus processing and stereo.** Check Main LR and TV master faders, output balance, PEQ/GEQ, compression, inserts, and delay. Check the bus format in **Setup → Mixer Config** and verify both sides of the downstream patch. If TV is mono, audition stereo keys, overheads, and FX through the actual mono path and listen for cancellation.
6. **Verify and record the TV-specific changes.** Once the baseline is understood, reduce or unassign the audience and pipe organ mics on the TV bus as intended and confirm Main LR is unaffected. Recheck the broadcast return with speech, music, FX, and the mute cues used in a service. Log the original settings, each change, and what was heard at the console and at the encoder.

## ME-1 checks if the SQ TV bus sounds right

- **Mono Out** is a balanced mono sum of left and right. It excludes the ME-1's built-in mic. If TV uses this jack, compare it with the SQ TV mix summed to mono before assuming there is an EQ problem.
- **Phones** is unbalanced stereo on one TRS jack. Use a stereo breakout to feed separate left and right line inputs; a plain TRS cable into a single balanced mono input can subtract left and right and make centered material sound thin or disappear. The Phones output also includes the ME-1's built-in mic if it is turned up.
- With the TV source selected, check its level and pan/balance, then check ME-1 master level, EQ, and limiter. Watch for **PK!** or **L** on peaks and check the broadcast input meter for clipping.

## Test log

- **2026-12-18:** Issue recorded from the supplied notes.
- **2026-12-18:** Operator reports a likely TV Aux with mostly post-fade sends. Exact bus, output patch, and pre-fade exceptions still need verification; no console changes or tests recorded.
- **2026-12-18:** Operator confirms that the TV-room ME-1 takes the TV mix as its only selected source and feeds the broadcast. ME slots, output jack, and broadcast input are still unverified.
- **2026-12-18:** Operator hears the difference in headphones at the SQ-6, before the ME-1 and broadcast chain. Prioritize the console comparison; the cause and exact PAFL settings are still unknown.
- **2026-12-18:** Photo review identifies Aux 9 as `TV` in `FBC 10:30` (Dec. 2 Strip Assign photo). The ME slot and broadcast input are still unverified.
- **2026-12-18:** Operator confirms Aux 9 and its physical button: first Mix Select in the third group of four.

## References

- Allen & Heath [SQ Routing](https://support.allen-heath.com/hc/en-gb/articles/45946654916753-SQ-Routing) — source taps, pre/post sends, DCA and Mute Group assignments, Matrix routing.
- Allen & Heath [SQ Operational Overview](https://support.allen-heath.com/hc/en-gb/articles/45189802074641-SQ-Operational-Overview) — sends on faders and mix copy/paste.
- Allen & Heath [SQ Setup](https://support.allen-heath.com/hc/en-gb/articles/45947065818769-SQ-Setup) — mixer configuration and stereo assignment.
- Allen & Heath [SQ Connections and Patching](https://support.allen-heath.com/hc/en-gb/articles/45261631285009-SQ-Connections-and-Patching), “ME Systems” — SQ ME output patch.
- Allen & Heath [ME-1 Getting Started Guide](https://support.allen-heath.com/hc/en-gb/articles/40901208174481-ME-1-Getting-Started-Guide) — output wiring, stereo links, master EQ, limiter, and local mic.
