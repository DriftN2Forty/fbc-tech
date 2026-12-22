# Church AV equipment inventory

Reviewed 2026-12-18 from the [photo and video collection](../pictures/README.md) and operator notes. Quantities are the number seen unless marked as reported. Photos span 2023–2026; settings, positions, and cable labels are snapshots. See the [signal-flow diagram](connections.md) for the current connection map.

## Booth, racks and stage

| Equipment | Qty. | Identification and evidence |
| --- | --- | --- |
| Allen & Heath SQ-6 digital mixer | 1 | Booth. Serial [`SQ6X-001003884`](../pictures/console/sq-6-serial-label.jpg). The [2023 diagnostics photo](../pictures/console/sq-6-firmware-diagnostics.jpg) shows firmware `1.5.1 r3927`; current firmware and show name unknown. The 2026 Input Patch screen shows `SLink dSNAKE` and `I/O Port Dante`; exact Dante card revision and subscriptions unknown. |
| Allen & Heath AR2412 AudioRack | 1 | SLink stagebox: installed **under the stage on the left side**, per the operator. 24 mic/line XLR inputs and 12 line XLR outputs. [Expander, Monitor and dSNAKE ports](../pictures/racks/ar2412-link-ports-and-line-outputs.jpg) are all cabled in the Nov. 2026 photo. |
| Analog XLR stage snakes | 3 reported | Each has eight inputs and four returns; only the inputs are wired. See the [under-stage snake map](connections.md#under-stage-snakes) for colors and socket ranges. |
| Apple iPad running SQ MixPad | 1 | [Tablet shows `Mon B` on Aux 2](../pictures/console/sq-mixpad-mon-b.jpg) in Feb. 2026. iPad model unknown. |
| Allen & Heath ME-1 personal mixer | 7 photographed on stage; 1 more reported in TV room | See the [stage assignment and serial register](#me-1-stage-register). Switch port assignments and the TV-room unit's serial are unknown. |
| TP-Link TL-SF1009P PoE+ switch | 1 photographed | Beside Snake 1; model visible in the 2026-12-21 photo. On-site check confirmed port `1` is cabled to AR2412 `EXPANDER`. Reported to be used for [ME-1 distribution](connections.md#me-1-distribution); downstream port assignments are unknown. |
| Seetronic SE8FF-X inline adapter | 1 photographed | Model visible in the 2026-12-21 photo. Confirmed on site between AR2412 `EXPANDER` and TP-Link switch port `1`; see [ME-1 distribution](connections.md#me-1-distribution). |
| Stage rack patch panel `S-01` | 1 photographed | Physical relabel from `S-001` is pending. Three occupied ports, numbered right to left. Port `1` connects to the booth via `DSN-001`; the far ends of `MON-001` and `SP-001` remain unknown. See [port and cable assignments](connections.md#stage-rack-patch-panel). |
| Sound booth single-port patch panel `B-01` | 1 photographed | Under the sound booth desk, marked [`B-01:1`](connections.md#booth-slink-patch-panel). Connects the blue SQ-6 `SLink` lead to `DSN-001`. |
| NEXO NXAMP4x2 MK2 amplifier/controllers | 2 | Upper `Y001`: serial `12120922001006`, `M10 7-12` on all four channels. Lower `Y002`: serial `12120922001018`, `L15 FR/OM`, `L15 BA`, `ID24 FRONT`, `L15 FR/OM` in display order. [Front displays](../pictures/racks/nexo-nxamp4x2-mk2-displays.jpg) and [rear labels](../pictures/racks/nexo-nxamp4x2-mk2-rear-labels.jpg) identify the amps; each has an `NXRM104` remote-control module. See [balanced audio and speaker cabling](connections.md#nexo-amplifier-cabling) and the separate [stage rack network cabling](connections.md#stage-rack-patch-panel). |
| Stage rack DMX splitter | 1 photographed | Interactive Technologies branding visible above the NEXO amps. Exact model and cable destinations are unverified. |
| Stage rack receptacles and power strip | 3 duplex boxes photographed; 1 strip confirmed | Two boxes feed the NEXO amps; the strip is plugged into the bottom box marked `5` and feeds the AR2412 and other rack equipment. See [stage rack power](connections.md#stage-rack-power) for box positions, markings, and the breaker follow-up. |
| Sanctuary loudspeakers | Inventory pending | [Suspended array visible](../pictures/stage/christmas-service-choir-and-orchestra.jpg). NEXO M10, L15 and ID24 are indicated by the amplifier presets; confirm physical cabinet models, count, and destinations per amp channel. |
| QSC USA 370 power amplifiers | 2 | Both in the sound booth. [Rack labels](../pictures/racks/stage-and-choir-monitor-amp-rack.jpg): upper `Monitor A` / stage monitors (Aux 1, unused); lower `Monitor B` / choir monitors (Aux 2, feeds two choir monitors), per the operator. |
| Galaxy Audio Hot Spot HS7 passive monitor | 2 photographed; 1 spare reported | Choir [left `305908`](../pictures/stage/galaxy-audio-hs7-choir-monitor-left-december.jpg) and [right `305909`](../pictures/stage/galaxy-audio-hs7-choir-monitor-right-december.jpg), both labeled 200 W, 16 Ω nominal. The right matches the earlier [serial photo](../pictures/stage/galaxy-audio-hs7-serial-and-ratings.jpg); it is not a new unit. The reported closet spare's serial is unknown. |
| NEXO ID24 stage floor front-fills | 2 photographed | Both marked `ID.24-T12040`: [left `1071102456`](../pictures/stage/front-fill-left-rear.jpg), [right `1071101566`](../pictures/stage/front-fill-right-rear.jpg). The operator says they pull the perceived sound down toward the stage for listeners in the front rows. Amp outputs and cable destinations are not yet traced. |
| Williams Sound PPA T35 assistive-listening transmitter | 1 | Operator identifies Matrix 1 `HEARIN` as its feed. The 2026-12-21 photos show `72.900 MHz WIDEBAND` and a cable in the XLR `Audio Input`. See [assistive listening](connections.md#assistive-listening-hearin) for open checks. |
| Assistive-listening receiver packs with earphones | Count unknown | Provided to people who need help hearing the service, per the operator. Receiver models and storage location are not documented. |
| Tascam CD-RW900SL CD recorder | 1 | [Above the wireless receivers](../pictures/wireless/tascam-cd-rw900sl-and-sennheiser-g4.jpg). Console labels `CD 1`, `CD 2`, and `CD Out` are visible; which inputs and outputs are wired to the Tascam is unknown. |
| Booth playback DI boxes | 3 | [Under-desk mount](../pictures/booth/mounted-click-tracks-and-propresenter-di-boxes.jpg): two marked `CLK/TRX`, one `ProPresenter`. The [video](../pictures/booth/click-tracks-di-box-mount.mp4) shows the mounting bracket and parallel high-Z jacks, low-Z output and ground lift. Appearance is consistent with a Whirlwind IMP 2; model badge is covered. |
| Radial ProD2 stereo DI boxes | 2 labeled on stage | [Model detail](../pictures/stage/radial-pro-d2-model.jpg); one box labeled [Lead / Keys](../pictures/stage/radial-pro-d2-lead-keys.jpg), the other [Gtr 4 / Bass](../pictures/stage/radial-pro-d2-gtr4-bass.jpg). Far-end socket assignments are not verified. |
| Roland FA-08 music workstation | 1 | [Dec. 21 stage photo](../pictures/stage/stage-keyboard-december.jpg) confirms the FA-08 badge. The [rear panel](../pictures/stage/roland-fa-08-rear-audio-outputs.jpg) shows balanced TRS `L/MONO` and `R`, plus `SUB OUTPUT` and `PHONES`. Installed cable and destination are unknown. |
| Grand piano microphones | 2 pictured | [Placement inside the piano](../pictures/stage/grand-piano-mic-placement.jpg); [DPA-marked gooseneck mount](../pictures/stage/dpa-grand-piano-mic-mount.jpg). Exact model unknown. |
| Other stage sources | Multiple | [Electronic drums](../pictures/stage/orchestra-setup-and-electronic-drums.jpg), [orchestra overhead/stand microphone](../pictures/stage/christmas-service-orchestra-overhead-mic-and-conductor.jpg), guitars/bass and pedalboards. [Musician position drawing](../pictures/stage/sanctuary-musician-position-drawing.jpg) records positions, with no cable or socket numbers. |
| Middle Atlantic UPS-S1500R | 1 | [Front label and indicators](../pictures/racks/middle-atlantic-ups-s1500r.jpg) below the amps and switch. Loads on individual outlets unknown. |
| Linksys MR7340 Wi-Fi router | 1 photographed | Booth device labeled `Audio Control`; the only Wi-Fi device reported in use for booth audio control. See [booth network port assignments](connections.md#booth-audio-control-network). |
| NETGEAR GS605v5 unmanaged gigabit Ethernet switch | 1 photographed | White five-port booth switch: port `2` to Linksys WAN, `3` to the upstairs TV-room PC, `4` labeled for TV-room camera control, and `5` to the Internet feed. See the [booth network map](connections.md#booth-audio-control-network) for exact labels and open traces. |
| Rack Ethernet switch labeled `ALL PORTS DANTE` | 1 photographed | [Rack photo](../pictures/racks/usa-370-and-dante-switch.jpg) shows eight copper access ports and two dual-purpose copper/SFP uplinks. Exact model and relationship to the booth audio-control network are unverified. |
| Booth workstations and lighting control | Models and counts pending | [Workstation view](../pictures/booth/sq-6-workstation-and-rack.jpg) and [lighting patch photo](../pictures/booth/lighting-console-dmx-patch.jpg). The latter shows DMX universes 1 and 2 and generic RGB and dimmer entries; fixture models unknown. |

## ME-1 stage register

Use is recorded from the photographed label, not inferred from the serial or switch port. Photos are from 2026-12-21.

| Use label | Serial as printed | Photo |
| --- | --- | --- |
| Piano | `ME1X-001024865` | [Label and serial](../pictures/stage/me-1-piano.jpg) |
| No use label visible | `ME1X-001023740` | [Serial](../pictures/stage/me-1-001023740.jpg) |
| John (tape; instrument not verified) | `ME1X-001024629` | [Tape and serial](../pictures/stage/me-1-001024629.jpg) |
| Drums | `ME1X-001021740` | [Label and serial](../pictures/stage/me-1-drums.jpg) |
| Guit3 | `ME1X-001026098` | [Tape and serial](../pictures/stage/me-1-guit3.jpg) |
| Faded tape; use unverified | `ME1X-001023045` | [Tape and serial](../pictures/stage/me-1-001023045.jpg) |
| Keys | `ME1X- 588212` | [Tape and serial](../pictures/stage/me-1-keys.jpg) |

The separate TV-room ME-1 and its broadcast role are [operator-reported](../issues/tv-mix-differs-from-main-lr.md); no serial was identified for it in this batch.

## Wireless microphone rack

The [rack overview](../pictures/wireless/sennheiser-receiver-rack-overview.jpg) and close-ups show **7 Sennheiser ew 100 G4 and 8 ew 100 G3 receivers**, including one G3 taped **“BAD / Not Used.”** The operator confirms the receiver rack is in the sound booth and feeds SQ-6 Local inputs. Exact Local socket numbers, RF band codes, and microphone transmitter models/counts still need checking. At least one [Sennheiser handheld](../pictures/console/sq-6-surface-and-mix-labels.jpg) is visible by the SQ-6.

**Antenna distribution:** The operator reports multiple units and identifies the [Sennheiser ASA 1](../pictures/wireless/ew-100-g3-asa-1-splitter.jpg) for the G3 section and the [Sennheiser ASA 214](../pictures/wireless/ew-100-g4-asa-214-splitter.jpg) for the G4 section. These are receiver antenna splitters. The full count, per-receiver A/B cabling, and the earlier report of a possibly missing antenna cover remain unverified.

| Receiver | Display label | MHz |
| --- | --- | ---: |
| G4 | Pink | 502.825 |
| G4 | Orange | 498.175 |
| G4 | Purple | 487.875 |
| G4 | Aqua | 481.050 |
| G4 | Maroon | 476.525 |
| G4 | HW1 | 523.325 |
| G4 | Kevin | 470.100 |
| G3 | Black | 555.750 |
| G3 | Red | 552.975 |
| G3 | Yellow | 549.400 |
| G3 | Green | 547.500 |
| G3 | Blue | 536.700 |
| G3 | Gray | 528.200 |
| G3 | White | 527.375 |
| G3 | “BAD / Not Used” (tape) | Unknown |

Sources: [G4 displays](../pictures/wireless/sennheiser-ew-100-g4-displays.jpg) and [G3 displays and inactive unit](../pictures/wireless/sennheiser-ew-100-g3-displays.jpg) from Nov. 15, plus the Dec. 13 [Blue/White close-up](../pictures/wireless/sennheiser-g3-blue-and-white-displays.jpg). `Gray` on the receiver is `Grey` in the Dec. 2 SQ scene. Receiver names are useful for matching channels once the cable paths are traced.

### Receiver model and serial register

Dec. 21 photos. The serials below are matched to the display names by rack position in the paired front/rear views. Where the rear label is missing, blocked, or inconsistent with the front display, the assignment is left open.

| Display name | Exact receiver model / band | Serial | Evidence |
| --- | --- | --- | --- |
| Pink / Purple / Maroon | EM 100 G4; band unknown | Not captured | [Front only](../pictures/wireless/ew-100-g4-pink-purple-maroon-front.jpg) |
| Orange | EM 100 G4 A1, 470–516 MHz | `4409028276` | [Front](../pictures/wireless/ew-100-g4-orange-aqua-hw1-front.jpg) / [rear](../pictures/wireless/ew-100-g4-orange-aqua-hw1-rear.jpg), top |
| Aqua | EM 100 G4 A1, 470–516 MHz | `4409027972` | Same pair, middle |
| HW1 | EM 100 G4; band unverified | Unverified | Same pair, bottom. Rear label shows A1 and `4409028197`, but the front shows `523.325 MHz`, outside that label's range. Check both sides of the same chassis on site. |
| Kevin | EM 100 G4 A1, 470–516 MHz | `4399027130` | [Front](../pictures/wireless/ew-100-g4-g3-kevin-black-front.jpg) / [rear](../pictures/wireless/ew-100-g4-g3-kevin-black-rear.jpg), above ASA 1 |
| Black | EM 100 G3; band not readable | Obscured | Same pair, below ASA 1 |
| Red | EM 100 G3 A, 516–558 MHz | `4112052219` | [Front](../pictures/wireless/ew-100-g3-red-yellow-front.jpg) / [rear](../pictures/wireless/ew-100-g3-red-yellow-rear.jpg), top |
| Yellow | EM 100 G3 A, 516–558 MHz | `4411046511` | Same pair, bottom |
| Green | EM 100 G3 A, 516–558 MHz | `4112052217` | [Front](../pictures/wireless/ew-100-g3-green-gray-front.jpg) / [rear](../pictures/wireless/ew-100-g3-green-gray-rear.jpg), top |
| Gray | EM 100 G3 A, 516–558 MHz | `4461048813` | Same pair, bottom |
| Blue | EM 100 G3 A, 516–558 MHz | `4112052218` | [Front](../pictures/wireless/ew-100-g3-blue-white-front.jpg) / [rear](../pictures/wireless/ew-100-g3-blue-white-rear.jpg), top |
| White | EM 100 G3 A, 516–558 MHz | `4461048811` | Same pair, bottom |
| `BAD / Not Used` | EM 100 G3; band unknown | Not captured | Tape visible in the [G3 splitter photo](../pictures/wireless/ew-100-g3-asa-1-splitter.jpg) |

## Wireless in-ear monitors

Three **Shure PSM300 P3T** transmitters in the AR2412/NEXO rack under the left side of the stage, fed by **Aux 3–8** through **AR2412 line outs 1–6**, per the operator. The [band labels](../pictures/wireless/shure-p3t-g20-band-and-antenna-mounts.jpg) read **G20, 488–512 MHz**. Tape labels and settings are visible in the [rack view](../pictures/wireless/shure-p3t-transmitters-and-color-labels.jpg) and the Dec. 13 close-ups. The Aux-to-output patch is pending the mixer export; output-to-P3T L/R assignments remain unverified.

| P3T | Position | L / R tape labels | Dec. 13 group/channel |
| --- | --- | --- | --- |
| [1](../pictures/wireless/shure-p3t-transmitter-1-display.jpg) | Top left | Red / Orange | 7 / 3 |
| [2](../pictures/wireless/shure-p3t-transmitters-2-and-3-displays.jpg) | Top right | Yellow / Gray | 7 / E |
| [3](../pictures/wireless/shure-p3t-transmitters-2-and-3-displays.jpg) | Second row right | Green / Black | 5 / 5 |

A separate [Shure P2T-H2 PSM TransMixer](../pictures/wireless/shure-p2t-h2-rear-label.jpg) is labeled **518–554 MHz**. Current channel and whether it is in regular use are unknown. Matching bodypack models and counts are unknown for both systems.

## Connection notes for the future diagram

### SQ input map: `FBC 10:30`, photographed 2026-12-02

The [Strip Assign photos](../pictures/README.md#console-and-patch) identify logical input numbers. The SLink/dSNAKE socket numbers below are the patch cells that can be read in the photos. A blank entry means the socket mapping is unknown from the available views: only part of the patch grid is visible and several cells are obscured.

| SQ input | Label | SLink socket |
| --- | --- | --- |
| 1–8 | MD, Kevin, Drums, CLK, TRX, Purple, Aqua, Maroon | `1` → Drums |
| 9–16 | HW1, Lead, OrganL, OrganC, OrganR, Black, Red, Orange | `2` → Lead |
| 17–24 | Yellow, Green, Blue, Grey, White, ProPr, Mac, Ip24 | |
| 25–28 | CD 1, Ip26, CD 2, Ip28 | |
| 29–36 | Bass, Gut1, Gut2, PnoLo, PnoHi, Gut5, Gut3, Gut4 | `3–10` respectively |
| 37–40 | Keys, ChoirL, ChoirC, ChoirR | `11` → Keys, `12` → ChoirL |
| 41/42, 43/44, 45/46, 47/48 | ST1, ST2, ST3, USB | |

Patch evidence: [Drums](../pictures/console/sq-6-slink-patch-md-to-maroon.jpg), [Lead](../pictures/console/sq-6-slink-patch-maroon-to-red.jpg), [Bass through Gut4](../pictures/console/sq-6-slink-patch-bass-to-gut4.jpg), [Keys and ChoirL](../pictures/console/sq-6-slink-patch-keys-to-usb.jpg).

The Nov. 29 photos show these XLR cable markings at the AR2412. Colors are approximate from the photos. Several numbers repeat, so match both ends before assigning a source.

| AR2412 inputs | Cable markings in socket order |
| --- | --- |
| [1–8](../pictures/racks/ar2412-inputs-01-08-and-output-cables.jpg) | Purple 1, white 4, green 1, purple 2, green 2, green 6, green 7, purple 5 |
| [9–14](../pictures/racks/ar2412-inputs-09-14-cable-markings.jpg) | Purple 3, purple 4, white 3, green 3, white 1, white 2 |

### Output paths and open cable traces

| Path | Evidence | What to verify for the diagram |
| --- | --- | --- |
| AR2412 ↔ SQ-6 | AR2412 `dSNAKE` ↔ [stage port `1`](connections.md#stage-rack-patch-panel) ↔ `DSN-001` ↔ [booth jack `B-01:1`](connections.md#booth-slink-patch-panel) ↔ blue lead ↔ SQ-6 `SLink`, per on-site trace and matching tags. | Cable route documented; no audio test reported for this trace. |
| SQ-6 TV → TV room → broadcast | [Strip Assign](../pictures/console/sq-6-strip-assign-inputs-37-48-and-tv.jpg) shows `TV` = **Aux 9**, strip 20. The operator confirms the first Mix Select button in the third group of four selects TV. Operator reports TV is the sole selected source on the TV-room ME-1, which feeds broadcast. | Record the SQ `I/O → ME` slot(s), physical route to the TV-room ME-1, its output jack (Mono Out or Phones), broadcast device/input, and mono/stereo format. |
| Main LR → sanctuary PA | SQ Main LR exists. The operator traced AR2412 outputs 9–10 to upper `Y001` inputs A/B and 11–12 to lower `Y002` inputs A/B; see the [NEXO cable map](connections.md#nexo-amplifier-cabling). | Verify the SQ bus-to-output patch for 9–12 and the amp input routing, then trace each amp output to its speakers. |
| SQ monitor buses → choir and Shure P3T | Operator confirms Aux 1 `Monitor A` is unused, Aux 2 `Monitor B` feeds two choir monitors via the booth amp, and Aux 3–8 feed the three P3Ts via AR2412 line outs 1–6. | Record the choir feed's output socket, amp channels and speakers. For the P3Ts, check the Aux-to-output patch in the mixer export, confirm each L/R input, and confirm red/Lance naming in the live IEM patch. |
| Matrix feeds | [Strip Assign](../pictures/console/sq-6-strip-assign-inputs-37-48-and-tv.jpg) shows Mtx1 `HEARIN`, Mtx2 `CD Out`, Mtx3 `LOBBY`. The operator identifies the PPA T35 as the `HEARIN` destination. | Verify the SQ output for `HEARIN` and trace `CD Out` and `LOBBY` to their destinations. The Tascam is a possible `CD Out` endpoint, not confirmed. |
| Wireless mics and playback into SQ | G3/G4 receiver audio goes to SQ Local inputs. The CLK/TRX and ProPresenter DI labels and SQ strip labels are documented above. | Trace each receiver output to its Local socket and each DI output to its destination; capture the complete SQ input patch. |
