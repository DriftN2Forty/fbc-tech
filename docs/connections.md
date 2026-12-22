# Church audio connections

This is the working signal-flow diagram for the SQ-6. **Solid arrows** show paths confirmed by the operator. **Solid lines without arrows** show traced cabling, not verified signal direction. **Dashed arrows** show links still to verify. See the [equipment inventory](equipment.md) for models, photos, and the partial SQ input patch.

[Open the standalone HTML signal-flow diagram](connections.html).

```mermaid
flowchart LR
    subgraph Booth["Sound booth"]
        RF["Sennheiser ew 100 G3 / G4 receivers"]
        SQ["Allen & Heath SQ-6"]
        BP["Single-port panel under desk · B-01:1"]
        QB["QSC USA 370 · Monitor B"]
        QA["QSC USA 370 · Monitor A<br/>Aux 1 unused"]
        RF -->|"Receiver audio → SQ Local inputs"| SQ
        SQ -->|"Aux 2 · Monitor B"| QB
    end

    subgraph StageLeft["Under left side of stage"]
        AR["Allen & Heath AR2412"]
        IEM["3 × Shure PSM300 P3T<br/>In-ear transmitters in the stagebox rack"]
        AR ---|"Line outs 1–6 · P3T L/R mapping pending"| IEM
        subgraph Patch["S-01 patch panel · relabel pending"]
            P1["1 · DSN-001"]
            P2["2 · MON-001"]
            P3["3 · SP-001"]
        end
        RISER["Rear of under-stage area · cables turn upward"]
    end

    subgraph SnakeLocations["Under-stage snake locations"]
        S1["Snake 1 · pink"]
        MEAD["Seetronic SE8FF-X adapter"]
        MESW["TP-Link TL-SF1009P · by Snake 1"]
        S2["Snake 2 · green"]
        S3["Snake 3 · white"]
    end

    subgraph Sanctuary["Sanctuary"]
        SRC["Stage sources"]
        CHOIR["Choir monitors · 2 × Galaxy Audio Hot Spot HS7"]
        subgraph AMPS["2 × NEXO NXAMP4x2 MK2"]
            LOWER["Y002 · lower amplifier"]
            UPPER["Y001 · upper amplifier"]
            LOWER ---|"Second network port · jumper"| UPPER
        end
        PA["House speakers"]
    end

    subgraph TVRoom["TV room"]
        ME["Allen & Heath ME-1"]
        TV["Broadcast audio input"]
        ME -->|"Analog feed · jack and input to verify"| TV
    end

    SRC -.->|"Exact stage jacks to verify"| SnakeLocations
    S1 -->|"AR2412 inputs 1–8"| AR
    S2 -->|"AR2412 inputs 9–16"| AR
    S3 -->|"AR2412 inputs 17–24"| AR
    SQ ---|"SLink · blue patch lead"| BP
    BP ---|"DSN-001 · matching tags"| P1
    P2 ---|"MON-001"| RISER
    P3 ---|"SP-001"| RISER
    P1 ---|"AR2412 dSNAKE"| AR
    AR ---|"AR2412 MONITOR"| P2
    P3 ---|"Switched network port"| LOWER
    AR ---|"EXPANDER · cable traced"| MEAD
    MEAD ---|"Switch port 1 · cable traced"| MESW
    SQ -->|"Aux 3–8 · IEM feeds"| IEM
    QB -->|"Speaker lines to left and right choir monitors"| CHOIR
    AR ---|"Line out 9 → input A · 10 → B"| UPPER
    AR ---|"Line out 11 → input A · 12 → B"| LOWER
    AMPS -.->|"Amp channels and speaker destinations to verify"| PA
    SQ -->|"Aux 9 · TV via ME; slot and cable route to verify"| ME
```

The **Aux 3–8** arrow shows which console mixes feed the P3Ts. The operator confirmed that AR2412 **line outs 1–6** feed the three transmitters. The mixer export is pending for the Aux-to-output patch; the assignment of each output to a specific P3T L/R input still needs confirmation.

## Console connections

| SQ-6 input or bus | Destination or source | Detail still to verify |
| --- | --- | --- |
| Local inputs | G3 and G4 receiver outputs in sound booth | Receiver-to-Local socket numbers |
| SLink | Blue patch lead → [booth jack `B-01:1`](#booth-slink-patch-panel) → `DSN-001` → [stage port `1`](#stage-rack-patch-panel) → AR2412 `dSNAKE` | Complete stage source patch; no audio test reported for this cable trace |
| Aux 1 `Monitor A` | Unused; Monitor A amp is in the booth | Whether any cable or SQ output patch is still assigned |
| Aux 2 `Monitor B` | Booth Monitor B amp → two Galaxy Audio Hot Spot HS7 choir monitors | SQ output socket and amp channels |
| Aux 3–8 | AR2412 line outs 1–6 → three Shure P3Ts in the rack | Aux-to-output patch from the mixer export and output-to-P3T L/R assignments; [rack tape labels](equipment.md#wireless-in-ear-monitors) are a tracing aid |
| Aux 9 `TV` | SQ saved patch: ME 38 (L) and 39 (R). Operator-reported path: TV-room ME-1 → broadcast audio input | ME-1 preset/key assignment, physical distribution route, ME-1 output jack, and broadcast input mode still to verify |
| Matrix 1 `HEARIN` | [Williams Sound PPA T35 → assistive-listening receiver packs](#assistive-listening-hearin) | SQ output socket and end-to-end reception |
| Main LR | Sanctuary PA; see [traced NEXO input cabling](#nexo-amplifier-cabling) | SQ bus-to-AR2412 patch for outputs 9–12, amp input routing, and speaker destinations |

## Assistive listening HEARIN

The operator confirmed that the SQ-6 fader labeled `HEARIN` is Matrix 1 (`Mtx1`) and identified it as the feed for the Williams Sound PPA T35 FM transmitter. The church provides personal receiver packs with earphones for people who need help hearing the service. This is separate from the Shure P3T musician in-ear system.

The 2026-12-21 photos show an XLR cable in the transmitter's rear `Audio Input` and `72.900 MHz WIDEBAND` on its display. The display also reads `OFF AIR` in the photo; that snapshot does not establish whether reception works during a service. The source socket for the XLR cable and receiver models/count are not yet documented. Check the SQ output patch and listen on a receiver pack at low volume during a coordinated sound check.

## Booth audio-control network

The Linksys `MR7340` is the only Wi-Fi device reported in use for booth audio control. Its Wi-Fi network name (SSID) is `Audio Control`, as reported on site. The white NETGEAR `GS605v5` is an unmanaged five-port gigabit Ethernet switch. Models are from the photographed labels; the port assignments below are from the on-site report on 2026-12-21.

| Device and port | Reported connection | Still to verify |
| --- | --- | --- |
| Linksys `Internet` (WAN) | Internet uplink from white NETGEAR port `2` | — |
| Linksys LAN `1` | SQ-6 `Network` port | — |
| Linksys LAN `2` | Cable labeled `Under Stage` | Operator suspects it feeds the NEXO amplifier network; possible match to `SP-001` at [stage panel port `3`](#stage-rack-patch-panel), not confirmed |
| NETGEAR port `2` | Linksys `Internet` (WAN) port | — |
| NETGEAR port `3` | Upstairs PC in the TV room | — |
| NETGEAR port `4` | TV-room camera control; cable label `Camera Control AV-HLC100` | Exact far-end device and jack |
| NETGEAR port `5` | Internet feed | Upstream jack or device not identified |

The SQ-6 `Network` connection above is separate from its `SLink` connection. Do not assign `Under Stage` to a particular stagebox or patch-panel port based on the tag alone. The relationship of the separate rack switch labeled `ALL PORTS DANTE` to this network has not been established.

**Disconnect test (operator report, 2026-12-21):** The operator unplugged port `2` on the black booth device (understood to be Linksys LAN `2`, tagged `Under Stage`). The operator reported all observed AR2412 connections stayed active. The report does not specify whether “active” means link indicators or audio, or whether the lead was reconnected afterward. No effect was observed at the stagebox during this check, but it did not identify the cable's destination. Continue by visually tracing or matching cable tags rather than repeating the disconnect during a service.

## Under-stage snakes

Three analog XLR snakes run between the AR2412 and three locations under the stage. Each is **8 inputs / 4 returns**; only the inputs are wired. The operator reports that ports 1–8 on each snake map in order to its AR2412 socket range below. For example, AR2412 input 22 is Snake 3/6 (Snake 3, port 6). Exact far-end locations and connected sources still need tracing.

| Snake | Color | AR2412 input sockets |
| --- | --- | --- |
| 1 | Pink | 1–8 |
| 2 | Green | 9–16 |
| 3 | White | 17–24 |

The [November 2026 plug markings](equipment.md#sq-input-map-fbc-1030-photographed-2026-12-02) show mixed colors within the first two socket groups; confirm how those markings relate to the snake colors before assigning individual channels.

## Booth SLink patch panel

The single-port panel under the sound booth desk is marked `B-01:1` in the photo. It joins the blue patch lead from SQ-6 `SLink` to the lead tagged `DSN-001`. The photo shows a blue tagged lead at the booth; the stage-side `DSN-001` cable at port `1` was reported black and patches to AR2412 `dSNAKE`.

**Label convention:** Use two-digit panel numbers (`B-01` for the booth, `S-01` for the stage) and append `:port` for a jack. Existing cable IDs such as `DSN-001` are unchanged.

## Stage rack patch panel

Originally labeled `S-001`; the physical change to `S-01` is pending. The planned jack IDs are `S-01:1`, `S-01:2`, and `S-01:3`. With the label facing you and the patch leads at the top, count ports **right to left**. The table records physical cabling confirmed on site; no signal or network traffic was tested.

| Port | Rack-side connection | Black cable tag (photo) | Far end of black cable |
| --- | --- | --- | --- |
| `1` (right) | AR2412 `dSNAKE` | `DSN-001` | [Single-port panel under the sound booth desk](#booth-slink-patch-panel), patched to SQ-6 `SLink` with a blue lead |
| `2` (middle) | AR2412 `MONITOR` | `MON-001` | Unknown |
| `3` (left) | Lower NEXO NXAMP4x2 MK2 switched network port | `SP-001` | Unknown; Linksys LAN `2` (`Under Stage`) is a candidate to check |

**On-site trace:** All three black cables (`DSN-001`, `MON-001`, and `SP-001`) were followed to the rear of the under-stage area, where they turn upward. `DSN-001` was subsequently identified at the booth panel by its matching tag. The south booth remains a possible, unconfirmed destination for `MON-001` and `SP-001`.

The lower amp's second network port is jumpered to the upper amp. Which network or traffic uses this chain is unverified. The port `1` cable was reported in text as `DNS-001`; its photographed tag reads `DSN-001`.

## NEXO amplifier cabling

Stage rack, 2026-12-21. The operator traced the AR2412 line outputs to the NEXO balanced XLR inputs. The rear photos establish each amp's serial number and show the speaker-output connections at the rack. Audio through the mapped inputs was not tested as part of this trace.

| NXAMP4x2 MK2 | Serial | Balanced input A | Balanced input B |
| --- | --- | --- | --- |
| `Y001` (upper) | `12120922001006` | AR2412 output `9` | AR2412 output `10` |
| `Y002` (lower) | `12120922001018` | AR2412 output `11` | AR2412 output `12` |

**Speaker-output side, from the photos:** `Y001` has plugs in all four output sockets (A `SPK-101`, B `SPK-102`, C `SPK-103`, D `SPK-104`). `Y002` has plugs in A (`SPK-105`), B (`SPK-106`) and D (tag obscured); its C socket is empty in the photo. Socket occupancy does not establish internal channel routing or speaker destinations.

**Still to trace:** The SQ bus-to-output patch for AR2412 outputs 9–12, how the amps route their inputs to output channels, the far ends of the speaker cables, and the remaining rack wiring, including the DMX splitter leads. The [stage rack network jumper](#stage-rack-patch-panel) is separate from the balanced audio connections above.

## Stage rack power

Three stacked duplex receptacle boxes beside the stage rack (2026-12-21). The photo shows faceplate markings `1`, `3`, and `5` from top to bottom, with a plug in the lower socket of each box. These markings do not establish breaker numbers.

| Box position | Photographed marking | Load reported on site |
| --- | --- | --- |
| Top | `1` | Amp 1: upper NEXO `Y001` |
| Middle | `3` | Amp 2: lower NEXO `Y002` |
| Bottom (third box) | `5` | Power strip confirmed plugged into this box. It feeds the AR2412 stagebox and the rest of the rack equipment, per the on-site report; individual loads not yet listed. |

**Follow-up:** Ask Facilities to identify and document the supplying panel and breaker(s) for all three boxes, including whether they share a circuit. Start with the panel directory; don't switch breakers during a service or without coordinating with the sound operator.

## ME-1 distribution

- **On-site cable confirmation (2026-12-21):** AR2412 `EXPANDER` → inline Seetronic `SE8FF-X` adapter → port `1` on the TP-Link `TL-SF1009P` switch by Snake 1. The switch is reported to be used for ME-1 connections; signal through this path was not independently verified.
- **Photo evidence:** Both `EXPANDER` (black locking plug) and `MONITOR` (white cable) are cabled. The adapter photo shows the `SE8FF-X` label, a locking plug on one side, and a clear RJ45 plug on the other. The switch photo shows its model label but not the cable entering port `1`.
- **Still to verify:** AR2412 `MONITOR` reaches [stage panel port `2`](#stage-rack-patch-panel); the far end of its black `MON-001` cable is unknown. The TP-Link switch's downstream port assignments and ME-1 destinations, including whether the TV-room unit uses it, are still unverified.
