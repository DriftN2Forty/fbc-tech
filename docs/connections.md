# Church audio connections

This is the working signal-flow diagram for the SQ-6. **Solid arrows** show paths confirmed by the operator. **Dashed arrows** show links still to verify. A confirmed path can still have unknown socket numbers. See the [equipment inventory](equipment.md) for models, photos, and the partial SQ input patch.

```mermaid
flowchart LR
    subgraph Booth["Sound booth"]
        RF["Sennheiser ew 100 G3 / G4 receivers"]
        SQ["Allen & Heath SQ-6"]
        QB["QSC USA 370 · Monitor B"]
        QA["QSC USA 370 · Monitor A<br/>Aux 1 unused"]
        RF -->|"Receiver audio → SQ Local inputs"| SQ
        SQ -->|"Aux 2 · Monitor B"| QB
    end

    subgraph StageLeft["Under left side of stage"]
        AR["Allen & Heath AR2412"]
        IEM["3 × Shure PSM300 P3T<br/>In-ear transmitters in the stagebox rack"]
        AR -.->|"Line-out sockets and P3T L/R pairs to verify"| IEM
    end

    subgraph SnakeLocations["Under-stage snake locations"]
        S1["Snake 1 · pink"]
        S2["Snake 2 · green"]
        S3["Snake 3 · white"]
    end

    subgraph Sanctuary["Sanctuary"]
        SRC["Stage sources"]
        CHOIR["Choir monitors · 2 × Galaxy Audio Hot Spot HS7"]
        AMPS["2 × NEXO NXAMP4x2 MK2"]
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
    SQ <-->|"SQ SLink ↔ AR2412 dSNAKE"| AR
    SQ -->|"Aux 3–8 · IEM feeds"| IEM
    QB -->|"Speaker lines to left and right choir monitors"| CHOIR
    SQ -.->|"Main LR · output patch and amp inputs to verify"| AMPS
    AMPS -.->|"Amp channels and speaker destinations to verify"| PA
    SQ -->|"Aux 9 · TV via ME; slot and cable route to verify"| ME
```

The **Aux 3–8** arrow shows which console mixes feed the P3Ts. The dashed arrow from the AR2412 shows the suspected physical connection. The transmitters are in the same rack, but the exact output sockets and L/R assignments still need tracing.

## Console connections

| SQ-6 input or bus | Destination or source | Detail still to verify |
| --- | --- | --- |
| Local inputs | G3 and G4 receiver outputs in sound booth | Receiver-to-Local socket numbers |
| SLink | AR2412 under the left side of the stage → see [under-stage snakes](#under-stage-snakes) for analog inputs | Far ends of the `EXPANDER` and `MONITOR` cables; complete stage source patch |
| Aux 1 `Monitor A` | Unused; Monitor A amp is in the booth | Whether any cable or SQ output patch is still assigned |
| Aux 2 `Monitor B` | Booth Monitor B amp → two Galaxy Audio Hot Spot HS7 choir monitors | SQ output socket and amp channels |
| Aux 3–8 | Three Shure P3Ts in the AR2412 rack | Output socket and exact Aux-to-transmitter L/R assignment; [rack tape labels](equipment.md#wireless-in-ear-monitors) are a tracing aid |
| Aux 9 `TV` | TV-room ME-1 → broadcast audio input | SQ `I/O → ME` slot(s), physical distribution route, and ME-1 output jack |
| Main LR | Sanctuary PA | Output patch to the NEXO amp inputs and amp-to-speaker wiring |

## Under-stage snakes

Three analog XLR snakes run between the AR2412 and three locations under the stage. Each is **8 inputs / 4 returns**; only the inputs are wired. This is the operator-reported grouping. Exact far-end locations, jack-to-socket order within each group, and source assignments still need tracing.

| Snake | Color | AR2412 input sockets |
| --- | --- | --- |
| 1 | Pink | 1–8 |
| 2 | Green | 9–16 |
| 3 | White | 17–24 |

The [November 2026 plug markings](equipment.md#sq-input-map-fbc-1030-photographed-2026-12-02) show mixed colors within the first two socket groups; confirm how those markings relate to the snake colors before assigning individual channels.
