---
source_pdf: "c35479683-datasheet.pdf"
sha256: "5b80c67cf80dd6ef999cea645380cd309a21350f7ea3d7035c25ecedf9e9d528"
title: "TPS61033-Q1 5.5-V 5.5-A 2.4-MHz Fully-Integrated Synchronous Boost Converter, with Output Discharge Function datasheet"
supplier_code: "C35479683"
part_number: "TPS61033QDRLRQ1"
manufacturer: "TI(德州仪器)"
language: en
pages: 30
text_pages: 30
scanned: false
parser: poppler-layout@1.1
---

# TPS61033-Q1 5.5-V 5.5-A 2.4-MHz Fully-Integrated Synchronous Boost Converter, with Output Discharge Function datasheet

> Language: `en` · Pages: 30 (30 with text). Read pin tables and specifications directly from this Markdown; inspect schematics, curves, and mechanical package drawings with `pdf.render_pages` (use `region` for 300 DPI crop zoom).

## Document Outline

- p.1 · L78 — 1 Features
- p.1 · L78 — 2 Applications
- p.1 · L78 — 3 Description
- p.2 · L149 — Table of Contents
- p.2 · L149 — 4 Device Comparison Table
- p.3 · L183 — 5 Pin Configuration and Functions
- p.4 · L229 — 6 Specifications
  - p.4 · L229 — 6.1 Absolute Maximum Ratings
  - p.4 · L229 — 6.2 ESD Ratings
  - p.4 · L229 — 6.3 Recommended Operating Conditions
  - p.4 · L229 — 6.4 Thermal Information
  - p.5 · L288 — 6.5 Electrical Characteristics
  - p.7 · L382 — 6.6 Typical Characteristics
- p.9 · L526 — 7 Detailed Description
  - p.9 · L526 — 7.1 Overview
  - p.9 · L526 — 7.2 Functional Block Diagram
  - p.10 · L574 — 7.3 Feature Description
    - p.10 · L574 — 7.3.1 Undervoltage Lockout
    - p.10 · L574 — 7.3.2 Enable and Soft Start
    - p.10 · L574 — 7.3.3 Setting the Output Voltage
    - p.10 · L574 — 7.3.4 Current Limit Operation
    - p.12 · L650 — 7.3.5 Pass-Through Operation
    - p.12 · L650 — 7.3.6 Power Good Indicator
    - p.12 · L650 — 7.3.7 Implement Output Discharge by PG function
    - p.13 · L713 — 7.3.8 Spread Spectrum Frequency Modulation
    - p.13 · L713 — 7.3.9 Overvoltage Protection
    - p.13 · L713 — 7.3.10 Output Short-to-Ground Protection
    - p.13 · L713 — 7.3.11 Thermal Shutdown
  - p.13 · L713 — 7.4 Device Functional Modes
    - p.13 · L713 — 7.4.1 PWM Mode
    - p.13 · L713 — 7.4.2 Power-Save Mode
- p.15 · L780 — 8 Application and Implementation
  - p.15 · L780 — 8.1 Application Information
  - p.15 · L780 — 8.2 Typical Application
    - p.15 · L780 — 8.2.1 Design Requirements
    - p.15 · L780 — 8.2.2 Detailed Design Procedure
      - p.15 · L780 — 8.2.2.1 Setting the Output Voltage
      - p.16 · L837 — 8.2.2.2 Inductor Selection
      - p.17 · L895 — 8.2.2.3 Output Capacitor Selection
      - p.17 · L895 — 8.2.2.4 Input Capacitor Selection
    - p.18 · L954 — 8.2.3 Application Curves
  - p.19 · L1016 — 8.3 Power Supply Recommendations
  - p.19 · L1016 — 8.4 Layout
    - p.19 · L1016 — 8.4.1 Layout Guidelines
    - p.20 · L1076 — 8.4.2 Layout Example
    - p.21 · L1106 — 8.4.3 Thermal Considerations
- p.22 · L1129 — 9 Device and Documentation Support
  - p.22 · L1129 — 9.1 Device Support
    - p.22 · L1129 — 9.1.1 Third-Party Products Disclaimer
  - p.22 · L1129 — 9.2 Receiving Notification of Documentation Updates
  - p.22 · L1129 — 9.3 Support Resources
  - p.22 · L1129 — 9.4 Trademarks
  - p.22 · L1129 — 9.5 Electrostatic Discharge Caution
  - p.22 · L1129 — 9.6 Glossary
- p.22 · L1129 — 10 Revision History
- p.22 · L1129 — 11 Mechanical, Packaging, and Orderable Information

## Page 1 (2745 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 1.]

                                                                                                                        SLVSH62 – NOVEMBER 2023

    TPS61033-Q1 5.5-V 5.5-A 2.4-MHz Fully-Integrated Synchronous Boost Converter,
                           with Output Discharge Function

1 Features                                                             3 Description
•   AEC-Q100 qualified:                                                The TPS61033-Q1 is a synchronous boost converter.
    – Device temperature grade 1: –40°C to +125°C                      The device provides a power supply solution for
        ambient operating temperature range                            portable equipment and smart devices, powered by
•   Functional Safety-Capable                                          various batteries and other power supplies. The
    – Documentation available to aid functional safety                 TPS61033-Q1 has a 5.5-A (typical) valley switch
        system design                                                  current limit and TPS610333-Q1 has 1.85-A (typical)
•   Input voltage range: 1.8V to 5.5 V                                 valley switch current limit over full temperature range.
•   Output voltage range: 2.2 V to 5.5 V (TPS61033)                    The TPS61033-Q1 uses adaptive, constant on-time
    – When FB is connected to VIN output voltage                       valley-current-control topology to regulate the output
        fixed 5.0 V (TPS61033X )                                       voltage and operates at a 2.4-MHz switching
•   Two valley switching current limit options                         frequency. There are two optional modes at light load
    – TPS61033-Q1: 5.5-A typical                                       by configuring the MODE pin: auto PFM mode and
    – TPS610333-Q1: 1.85-A typical                                     forced PWM. These modes balance the efficiency
•   High efficiency and power capability                               and noise immunity in light load. The TPS61033-Q1
    – Two 25-mΩ (LS) / 46-mΩ (HS) MOSFETs                              consumes a 20 µA quiescent current from VIN at
    – Support up to 2.4 MHz with small L-C                             light load condition. During shutdown, the TPS61033-
    – Up to 93.42% efficiency at VIN = 3.3 V, VOUT = 5                 Q1 is completely disconnected from the input power
        V, and IOUT = 1 A                                              and only consumes a 0.1 µA current to achieve
    – Up to 90.78% efficiency at VIN = 3.3 V, VOUT = 5                 long battery life. The TPS61033-Q1 has a 5.75-V
        V, and IOUT = 2 A                                              output overvoltage protection, an output short circuit
•   Extends the system operating time                                  protection, and thermal shutdown protection.
    – Typical 20-μA quiescent current into VIN pin                     The TPS61033-Q1 offers a small solution size with
    – Typical 5.3μA quiescent current into VOUT pin                    a 2.1mm × 1.6mm SOT-5X3 (8) package and a
    – Typical 0.1-μA shutdown current                                  minimum amount of external components.
•   ±1.5% Reference voltage accuracy over –40°C to
    +125°C                                                                                   Device Information
                                                                                                                  (1)
•   Power good output with window comparator                                 PART NUMBER              PACKAGE                BODY SIZE (NOM)
•   Pin-selectable auto PFM or forced PWM mode at                      TPS61033-Q1             SOT-5X3 (8)                   2.10 mm × 1.20 mm
    light load                                                         TPS610333-Q1            SOT-5X3 (8)                   2.10 mm × 1.20 mm
•   Spread spectrum frequency modulation
•   Pass-through mode when VIN > VOUT                                  (1)     For all available packages, see the orderable addendum at
                                                                               the end of the data sheet.
•   Safety and robust operation features
    – True disconnection between input and output                                                         L1

        during shutdown                                                                                 0.47 µH
    – Output overvoltage and thermal shutdown                                     C1

        protections                                                                              VIN                    SW
    – Output short-circuit protection
                                                                                                                    VOUT
•   2.1-mm × 1.6-mm SOT-5X3 8-Pin package                                          PWM
                                                                                                 GND
                                                                                                                                           C2
                                                                                                                                 R3   R1

2 Applications                                                           PFM
                                                                                                 MODE                   PG

•   Tablet (multimedia)                                                            ON
                                                                                                 EN                     FB
                                                                                                                                      R2
•   Smart speaker                                                        OFF

•   Mobile POS
                                                                                         Typical Application Circuit

     An IMPORTANT NOTICE at the end of this data sheet addresses availability, warranty, changes, use in safety-critical applications,
     intellectual property matters and other important disclaimers. PRODUCTION DATA.

## Page 2 (2581 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 2.]

SLVSH62 – NOVEMBER 2023                                                                                                                                           www.ti.com

                                                                        Table of Contents
1 Features............................................................................1      7.4 Device Functional Modes..........................................13
2 Applications..................................................................... 1      8 Application and Implementation.................................. 15
3 Description.......................................................................1        8.1 Application Information............................................. 15
4 Device Comparison Table...............................................2                    8.2 Typical Application.................................................... 15
5 Pin Configuration and Functions...................................3                        8.3 Power Supply Recommendations.............................19
6 Specifications.................................................................. 4         8.4 Layout....................................................................... 19
  6.1 Absolute Maximum Ratings........................................ 4                   9 Device and Documentation Support............................22
  6.2 ESD Ratings............................................................... 4           9.1 Device Support......................................................... 22
  6.3 Recommended Operating Conditions.........................4                             9.2 Receiving Notification of Documentation Updates....22
  6.4 Thermal Information....................................................4               9.3 Support Resources................................................... 22
  6.5 Electrical Characteristics.............................................5               9.4 Trademarks............................................................... 22
  6.6 Typical Characteristics................................................ 7              9.5 Electrostatic Discharge Caution................................22
7 Detailed Description........................................................9              9.6 Glossary....................................................................22
  7.1 Overview..................................................................... 9      10 Revision History.......................................................... 22
  7.2 Functional Block Diagram........................................... 9                11 Mechanical, Packaging, and Orderable
  7.3 Feature Description...................................................10               Information.................................................................... 22

4 Device Comparison Table
                                                            Table 4-1. Device comparison table
                                                 Valley Switch Current Limit              Output Voltage (typ)
           PART NUMBER                                                                                                                        Spread Spectrum
                                                            (typ)
             TPS61033-Q1                                        5.5 A                                  2.2V~5.5V                                       YES
            TPS610333-Q1                                       1.85 A                                   Fixed 5V                                       YES

2       Submit Document Feedback                                                                                          Copyright © 2023 Texas Instruments Incorporated

## Page 3 (965 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 3.]

www.ti.com                                                                                                                SLVSH62 – NOVEMBER 2023

5 Pin Configuration and Functions

                                                   VIN      1                              8     VOUT

                                                    EN      2                              7     SW

                                               MODE         3                              6     GND

                                                     PG     4                              5     FB

                                         Figure 5-1. DRL Package 8-Pin SOT583 Top View

                                                           Table 5-1. Pin Functions
               PIN
                                         I/O                                                 DESCRIPTION
     NAME         NO.
       VIN               1                I          IC power supply input
                                                     Enable logic input. Logic high voltage enables the device. Logic low voltage disables the
       EN                2                I
                                                     device and turns it into shutdown mode.
                                                     Operation mode selection in the light load condition. When it is connected to logic high
     MODE                3                I          voltage, the device works in forced PWM mode. When it is connected to logic low voltage,
                                                     the device works in auto PFM mode.

       PG                4               O           Power good indicator and open drain output

                                                     TPS61033-Q1: Voltage feedback of adjustable output voltage, when FB connect to VIN,
                                                     output voltage is fixed 5.0 V.
       FB                5                I
                                                     TPS610333-Q1: Only support fixed 5.0 V output voltage, engineer needs to connected FB
                                                     pin to VIN pin.

      GND                6              PWR          Ground pin of the IC
                                                     The switch pin of the converter. It is connected to the drain of the internal low-side power
       SW                7              PWR
                                                     MOSFET and the source of the internal high-side power MOSFET.
     VOUT                8              PWR          Boost converter output

Copyright © 2023 Texas Instruments Incorporated                                                                  Submit Document Feedback           3

## Page 4 (2329 chars)

SLVSH62 – NOVEMBER 2023                                                                                                                                 www.ti.com

6 Specifications
6.1 Absolute Maximum Ratings
over operating free-air temperature range (unless otherwise noted)(1)
                                                                                                                             MIN             MAX         UNIT
                                                            VIN, EN, FB, SW, VOUT                                            –0.3                 7       V
    Voltage range at terminals(2)                           SW spike at 10ns                                                 –0.7                 8       V
                                                            SW spike at 1ns                                                  –0.7                 9       V
    Operating junction temperature, TJ                                                                                       –40             150          °C
    Storage temperature, Tstg                                                                                                –65             150          °C

(1)          Operation outside the Absolute Maximum Ratings may cause permanent device damage. Absolute Maximum Ratings do not imply
             functional operation of the device at these or any other conditions beyond those listed under Recommended Operating Conditions.
             If used outside the Recommended Operating Conditions but within the Absolute Maximum Ratings, the device may not be fully
             functional, and this may affect device reliability, functionality, performance, and shorten the device lifetime.
(2)          All voltage values are with respect to network ground terminal.

6.2 ESD Ratings
                                                                                                                                           VALUE          UNIT
                                                      Human-body model (HBM), per ANSI/ESDA/JEDEC JS-001(1)                                ±2000
    V(ESD)        Electrostatic discharge                                                                                                                  V
                                                      Charged-device model (CDM), per JEDEC specification JESD22-C101(2)                   ±750

(1)          JEDEC document JEP155 states that 500-V HBM allows safe manufacturing with a standard ESD control process. Manufacturing with
             less than 500-V HBM is possible with the necessary precautions. Pins listed as ±2000 V may actually have higher performance.
(2)          JEDEC document JEP157 states that 250-V CDM allows safe manufacturing with a standard ESD control process. Manufacturing with
             less than 250-V CDM is possible with the necessary precautions. Pins listed as ±500 V may actually have higher performance.

6.3 Recommended Operating Conditions
over operating free-air temperature range (unless otherwise noted)
                                                                                                              MIN             NOM             MAX        UNIT
    VIN                Input voltage range                                                                     1.8                                5.5      V
    VOUT               Output voltage setting range                                                            2.2                                5.5      V
    L                  Effective inductance range                                                             0.33             0.47               1.3     µH
    CIN                Effective input capacitance range                                                       1.0              4.7                       µF
                                                                                    Iout <= 1A                  4                10           1000        µF
    COUT               Effective output capacitance range
                                                                                    Iout > 1A                  10                20           1000        µF
    TJ                 Operating junction temperature                                                         –40                              125        °C

6.4 Thermal Information
                                                                                                TPS61033-Q1                  TPS61033-Q1
                                THERMAL METRIC(1)                                      DRL (SOT583)- 8 PINS             DRL (SOT583)- 8 PINS             UNIT
                                                                                                 Standard                        EVM(2)
    RθJA              Junction-to-ambient thermal resistance                                       117.5                            65.8                 °C/W
    RθJC              Junction-to-case thermal resistance                                          40.0                             NA                   °C/W
    RθJB              Junction-to-board thermal resistance                                         23.0                             NA                   °C/W
    ΨJT               Junction-to-top characterization parameter                                    2.8                             1.0                  °C/W
    ΨJB               Junction-to-board characterization parameter                                 22.9                             28.4                 °C/W

(1)          For more information about traditional and new thermal metrics, see the Semiconductor and IC Package Thermal Metrics application
             report.
(2)          Measured on TPS61033EVM, 4-layer, 2oz copper NA PCB.

4            Submit Document Feedback                                                                                Copyright © 2023 Texas Instruments Incorporated

## Page 5 (2240 chars)

www.ti.com                                                                                                            SLVSH62 – NOVEMBER 2023

6.5 Electrical Characteristics
TJ = –40°C to 150°C, VIN = 3.3 V and VOUT = 5.0 V. Typical values are at TJ = 25°C (unless otherwise noted)
                      PARAMETER                                           TEST CONDITIONS               MIN        TYP       MAX     UNIT
 POWER SUPPLY
 VIN             Input voltage range                                                                     1.8                   5.5    V
                                                            VIN rising                                              1.7       1.79    V
 VIN_UVLO        Under-voltage lockout threshold
                                                            VIN falling                                             1.6               V
 VIN_HYS         VIN UVLO hysteresis                                                                                65                mV
                                                            IC enabled, No load, No switching VIN =
                 Quiescent current into VIN pin             1.8 V to 5.5 V, VFB = VREF + 0.1 V, TJ up    13         20         25     µA
                                                            to 125°C
 IQ
                                                            IC enabled, No load, No switching VOUT =
                 Quiescent current into VOUT pin            2.2 V to 5.5 V, VFB = VREF + 0.1 V, TJ up               5.3         9     µA
                                                            to 125°C
 ISD             Shutdown current into VIN and SW pin       IC disabled, VIN = VSW = 3.3 V, TJ = 25°C               0.1        0.2    µA
 OUTPUT
 VOUT            Output voltage setting range                                                            2.2                   5.5    V
                                                            FB connected to VIN
 VOUT (fixed 5V) Fixed output voltage                                                                   4.93         5        5.07    V
                                                            VIN < VOUT, PWM mode
 VREF            Reference voltage at the FB pin            PWM mode                                    591        600        609     mV
 VREF            Reference voltage at the FB pin            PFM mode                                               606                mV
 VOVP            Output over-voltage protection threshold   VOUT rising                                  5.5       5.75        6.0    V
 VOVP_HYS        Over-voltage protection hysteresis                                                                0.11               V
 IFB_LKG         Leakage current at FB pin                  TJ = 25°C                                                4         25     nA
 IFB_LKG         Leakage current at FB pin                  TJ = 125°C                                               5         30     nA
                                                            IC disabled, VIN = 0 V, VSW = 0 V, VOUT =
 IVOUT_LKG       Leakage current into VOUT pin                                                                      0.2        0.5    µA
                                                            5.5 V, TJ = 25°C
 tss             Soft startup time                          Internal SS ramp time                                  0.86               ms
 POWER SWITCH
 RDS(on)         High-side MOSFET on resistance             VOUT = 5.0 V                                            46               mOhm
 RDS(on)         Low-side MOSFET on resistance              VOUT = 5.0 V                                            25               mOhm
 fSW             Switching frequency                        VIN = 3.3 V, VOUT = 5.0 V, PWM mode          2.0        2.4        2.8   MHz
 tON_min         Minimum on time                                                                         20         48         65     ns
 tOFF_min        Minimum off time                                                                                   35         70     ns
                                                            VIN = 3.3 V, VOUT = 5.0 V TPS61033-Q1,
 ILIM_SW         Valley current limit                                                                   4.88        5.5       6.48    A
                                                            MODE=0
                                                            VIN = 3.3 V, VOUT = 5.0 V TPS61033-Q1,
 ILIM_SW         Valley current limit                                                                   4.88        5.5       6.48    A
                                                            MODE=1
                                                            VIN = 3.3 V, VOUT = 5.0 V TPS610333-
 ILIM_SW         Valley current limit                                                                   1.45       1.85       2.35    A
                                                            Q1, MODE=0
                                                            VIN = 3.3 V, VOUT = 5.0 V TPS610333-
 ILIM_SW         Valley current limit                                                                   1.55       2.05       2.75    A
                                                            Q1, MODE=1
 IREVERSE        Reverse current limit (MODE=1)             VIN = 3.3 V, VOUT = 5.0 V; MODE = 1                    -1.4               A
 ILIM_CHG        Pre-charge current                         VIN = 1.8 - 5.5 V, VOUT < 0.4 V                        330                mA
                                                            VIN = 2.4 V, VOUT > 0.4 V ; TPS610333-
 ILIM_CHG_max    Maximum pre-charge current                                                                        800       1000     mA
                                                            Q1
 LOGIC INTERFACE
 VEN_H           EN logic high threshold                    VIN > 1.8 V or VOUT > 2.2 V                                        1.2    V
 VEN_L           EN logic low threshold                     VIN > 1.8 V or VOUT > 2.2 V                  0.4                          V
 VMODE_H         MODE Logic high threshold                  VIN > 1.8 V or VOUT > 2.2 V                                        1.2    V
 VMODE_L         MODE Logic Low threshold                   VIN > 1.8 V or VOUT > 2.2 V                  0.4                          V
 RDOWN           EN pins internal pull-down resistor                                                                10               MOhm
 RDOWN           MODE pins internal pull-down resistor                                                               1               MOhm
 POWER GOOD
 PGDOV           PGOOD upper threshold                      % of VOUT setting                           105        107        110     %

Copyright © 2023 Texas Instruments Incorporated                                                                Submit Document Feedback     5

## Page 6 (654 chars)

SLVSH62 – NOVEMBER 2023                                                                                                              www.ti.com

6.5 Electrical Characteristics (continued)
TJ = –40°C to 150°C, VIN = 3.3 V and VOUT = 5.0 V. Typical values are at TJ = 25°C (unless otherwise noted)
                         PARAMETER                                     TEST CONDITIONS              MIN          TYP          MAX      UNIT
    PGDUV           PGOOD lower threshold                 % of VOUT setting                          91            93           95       %
                    PGOOD upper threshold (rising and
    PGDHYST                                               % of VOUT setting                                       2.5                    %
                    falling)
    tPGDFLT(rise)   Delay time to PGOOD high signal                                                               1.3                   ms
    tPGDFLT(fall)   Glitch filter time of PGOOD                                                                    33                    µs
    SPREAD SPECTRUM
    FDITHER                                               VIN = 3.3 V, VOUT = 5.0 V                              ±6%                     %
    FPATTERN                                              VOUT > 3.0 V                                             11                   kHz
    PROTECTION
    TSD             Thermal shutdown threshold            TJ rising                                              170                     °C
    TSD             Thermal shutdown threshold            TJ falling                                             155                     °C
    TSD_HYS         Thermal shutdown hysteresis           TJ falling below TSD                                     15                    °C

6           Submit Document Feedback                                                               Copyright © 2023 Texas Instruments Incorporated

## Page 7 (1232 chars)

> [Formula glyph warning: custom math symbols may be mangled in plain text; verify equations visually with `pdf.render_pages` on page 7.]

www.ti.com                                                                                                                                                                 SLVSH62 – NOVEMBER 2023

6.6 Typical Characteristics
VIN = 3.3 V, VOUT = 5 V, TJ = 25°C, unless otherwise noted

                           100                                                                                                100
                            90
                                                                                                                               95
                            80
                            70
                                                                                                                               90

   Efficiency (%)                                                                                    Efficiency (%)
                            60
                            50                                                                                                 85
                            40
                                                                                                                               80
                            30
                                                                                     VIN=2.0 V                                                                                           VIN=2.0 V
                            20                                                       VIN=3.3 V                                                                                           VIN=3.3 V
                                                                                                                               75
                            10                                                       VIN=3.6 V                                                                                           VIN=3.6 V
                                                                                     VIN=4.2 V                                                                                           VIN=4.2 V
                             0                                                                                                 70
                            0.0001          0.001       0.01     0.05    0.2    0.5 1       2 3 45                             0.0001            0.001         0.01     0.05    0.2   0.5 1   2 3 45
                                                      Output Current (A)                                                                                     Output Current (A)
                              VIN = 2.0 V, 3.3 V, 3.6 V, 4.2 V; L = 0.47 μH, PWM Mode                                         VIN = 2.0 V, 3.3 V, 3.6 V, 4.2 V; L = 0.47 μH, Auto PFM Mode
                            Figure 6-1. Efficiency vs Output Current VOUT = 5 V                                                Figure 6-2. Efficiency vs Output Current VOUT = 5 V
                           5.07                                                                                               5.15

                           5.04
                                                                                                                               5.1

   Output Voltage (V)                                                                                Output Voltage (V)
                           5.01

                           4.98                                                                                               5.05

                           4.95
                                       VIN=2.0V                                                                                 5          VIN=2.0V
                           4.92        VIN=3.3V                                                                                            VIN=3.3V
                                       VIN=3.6V                                                                                            VIN=3.6V
                                       VIN=4.2V                                                                                            VIN=4.2V
                           4.89                                                                                               4.95
                             0.0001         0.001       0.01     0.05    0.2    0.5 1       2 3 45                              0.0001           0.001         0.01     0.05    0.2   0.5 1   2 3 45
                                                      Output Current (A)                                                                                     Output Current (A)
                                      VIN = 2.0 V, 3.3 V, 3.6 V, 4.2 V; VOUT = 5 V                                                        VIN = 2.0 V, 3.3 V, 3.6 V, 4.2 V; VOUT = 5 V
                                  Figure 6-3. Load Regulation in Forced PWM                                                            Figure 6-4. Load Regulation in Auto PFM
                           2000                                                                                               604

                           1800

                           1600
                                                                                                                              602

   Precharge Current (A)                                                                             Reference Voltage (mV)
                           1400

                           1200
                                                                                                                              600
                           1000

                            800

                            600                                                                                               598
                                                                                     Tj=-40°C
                            400                                                      Tj=25°C
                                                                                     Tj=85°C
                            200                                                                                               596
                                  0   0.5     1     1.5   2      2.5     3     3.5      4      4.5                              -60        -30           0     30      60       90      120     150
                                                      Output Voltage (V)                                                                                     Temperature (C)
                                             VIN = 5.0 V; VOUT = 0 V to 4.5 V                                                            VIN = 3.3 V; VOUT = 5 V, TJ = –40°C to +125°C
                             Figure 6-5. Pre-charge Current vs Output Voltage                                                        Figure 6-6. Reference Voltage vs Temperature

Copyright © 2023 Texas Instruments Incorporated                                                                                                                   Submit Document Feedback             7

## Page 8 (958 chars)

> [Formula glyph warning: custom math symbols may be mangled in plain text; verify equations visually with `pdf.render_pages` on page 8.]

SLVSH62 – NOVEMBER 2023                                                                                                                                                             www.ti.com

6.6 Typical Characteristics (continued)
VIN = 3.3 V, VOUT = 5 V, TJ = 25°C, unless otherwise noted

                              22                                                                                            7.5
                                                                                                                                       Vout=2.2V
                             21.5                                                                                                      Vout=3.3V
                                                                                                                             7
                              21                                                                                                       Vout=5.0V
                                                                                                                            6.5

    Quiescent Current (A)                                                                         Quiescent Current (A)
                             20.5
                              20                                                                                             6

                             19.5                                                                                           5.5
                              19
                                                                                                                             5
                             18.5
                                                                                                                            4.5
                              18                                                      Vin=1.8V
                             17.5                                                     Vin=3.3V                               4
                                                                                      Vin=3.6V
                              17                                                                                            3.5
                                -40      -20   0     20      40    60      80   100    120   140                               -40    -20   0      20      40    60      80   100   120   140
                                                          Temperature (C)                                                                              Temperature (C)
                              VIN = 1.8 V, 3.3 V 3.6 V; VOUT = 5 V, TJ = –40°C to +125°C,                                    VIN = 1.8 V; VOUT = 2.2 V, 3.3 V, 5 V, TJ = –40°C to +125°C,
                                                      No switching                                                                                  No switching
                             Figure 6-7. Quiescent Current into VIN vs Temperature                                    Figure 6-8. Quiescent Current into VOUT vs Temperature
                             2.4                                                                                            115
                                         Vin=1.8V
                                         Vin=3.3V
                              2                                                                                             110
                                         Vin=5V

    Shutdown Current (A)
                                                                                                                            105
                             1.6

                                                                                                   Voltage (V)
                                                                                                                            100
                             1.2
                                                                                                                             95
                             0.8
                                                                                                                             90
                                                                                                                                       OV Tripping
                             0.4                                                                                                       OV Recovery
                                                                                                                             85        UV Recovery
                                                                                                                                       UV Tripping
                              0                                                                                              80
                              -40       -20    0    20      40    60      80    100    120   140                              -40     -20   0      20      40    60      80   100   120   140
                                                         Temperature (C)                                                                               Temperature (C)

                                   VIN = VSW = 1.8 V, 3.3 V, 5 V; VOUT = 0 V; TJ = –40°C to                                          VIN = 3.3 V; VOUT = 5 V; TJ = –40°C to +125°C
                                                           +125°C                                                                 Figure 6-10. PGOOD threshold vs Temperature
                                    Figure 6-9. Shutdown Current vs Temperature

8                            Submit Document Feedback                                                                                              Copyright © 2023 Texas Instruments Incorporated

## Page 9 (1144 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 9.]

www.ti.com                                                                                                       SLVSH62 – NOVEMBER 2023

7 Detailed Description
7.1 Overview
The TPS61033-Q1 is a fully-integrated synchronous boost converter and operates from an input voltage supply
range from 1.8 V to 5.5 V with 5.5-A (typical) valley switch current limit. The TPS61033-Q1 operates at 2.4-MHz
switching frequency. There are two optional modes at light load by configuring the MODE pin: auto PFM mode
and forced PWM to balance the efficiency and noise immunity in light load. The TPS61033-Q1 consumes an
20-μA quiescent current from VIN at light load condition. During shutdown, the TPS61033-Q1 is completely
disconnected from the input power and only consumes a 0.1-μA current to achieve long battery life. During PWM
operation, the converter uses adaptive constant on-time valley current mode control scheme to achieve excellent
line regulation and load regulation and allows the use of a small inductor and ceramic capacitors. Internal loop
compensation simplifies the design process while minimizing the number of external components.
7.2 Functional Block Diagram
                                                                                 SW

                                                                                  7

                               Undervoltage                 VIN   VOUT
    VIN    1                                                                                                                  8 VOUT
                                 Lockout

    EN     2
                                                            Gate Driver                                 Valley Current
                                    Logic
                                                                                                             Sense
MODE       3
                                                                                                                              6 GND

                              Thermal
                             Shutdown
     PG    4
                                   Over Voltage
                                    and Short               PWM Control
                         VOUT                                                                       –                         5 FB
                                      Circuit
                                                                                  So Startup      EA
                                                                                                    +
                                    Protec on

                              PGOOD                                                                         VREF

Copyright © 2023 Texas Instruments Incorporated                                                         Submit Document Feedback      9

## Page 10 (2832 chars)

SLVSH62 – NOVEMBER 2023                                                                                                 www.ti.com

7.3 Feature Description
7.3.1 Undervoltage Lockout
The TPS61033-Q1 has a built-in undervoltage lockout (UVLO) circuit to ensure the device working properly.
When the input voltage is above the UVLO rising threshold of 1.7 V (typical), the TPS61033-Q1 can be enabled
to boost the output voltage. The device is disabled when the falling voltage at the VIN pin trips the UVLO
falling threshold, which is 1.6 V (typical). A hysteresis of 100 mV (typical) is added so that the device cannot be
enabled again until the input voltage exceeds 1.7 V (typical). This function is implemented to prevent the device
from malfunctioning when the input voltage is between UVLO rising and falling threshold.
7.3.2 Enable and Soft Start
When the input voltage is above the UVLO rising threshold and the EN pin is pulled to a voltage above 1.2 V,
the TPS61033-Q1 is enabled and starts up. To minimize the inrush current during start up, the TPS61033-Q1
has a soft start up function. At the beginning, the TPS61033-Q1 enters pre-charge phase and charges the output
capacitors with a current of approximately 330 mA when the output voltage is below 0.4 V. When the output
voltage is charged above 0.4 V, the output current is changed to having output current capability to drive the 2-Ω
resistance load. To minimize the inrush current further, the TPS610333-Q1 has a maximum pre-charge current
of 900 mA(typical). After the output voltage reaches the input voltage, the TPS61033-Q1 starts switching, and
the reference voltage ramps up a 0.8 mV/μs. When the voltage at the EN pin is below 0.4 V, the internal enable
comparator turns the device into shutdown mode. In the shutdown mode, the device is entirely turned off. The
output is disconnected from input power supply.
7.3.3 Setting the Output Voltage
There are two ways to set the output voltage of the TPS61033-Q1: adjustable or fixed. If the FB is connected
to VIN, the TPS61033-Q1 works as a fixed 5.0-V output voltage version, the TPS61033-Q1 uses the internal
resistor divider.
The output voltage is also can be set by an external resistor divider (R1, R2 in Figure 8-1). When the output
voltage is regulated, the typical voltage at the FB pin is VREF. Thus the resistor divider is determined by Equation
5.

        §V          ·
     R1 ¨ OUT      1¸ u R2
        © VREF      ¹                                                                                                       (1)

where
•    VOUT is the regulated output voltage
•    VREF is the internal reference voltage at the FB pin
TPS610333-Q1 can only support fixed 5.0-V output voltage, so engineer needs to connected FB pin to VIN pin
rather than external resistor divider
7.3.4 Current Limit Operation
The TPS61033-Q1 uses a valley current limit sensing scheme. Current limit detection occurs during the off-time
by sensing of the voltage drop across the synchronous rectifier.
When the load current is increased such that the inductor current is above the current limit within the whole
switching cycle time, the off-time is increased to allow the inductor current to decrease to this threshold before
the next on-time begins (so called frequency foldback mechanism). When the current limit is reached, the output
voltage decreases during further load increase.
The maximum continuous output current (IOUT(LC)), before entering current limit (CL) operation, can be defined
by Equation 2.

                       §         1        ·
     IOUT(CL)    1 D u ¨ ILIM      'I
                       ©         2 L P P ¸¹                                                                                 (2)

10    Submit Document Feedback                                                         Copyright © 2023 Texas Instruments Incorporated

## Page 11 (348 chars)

www.ti.com                                                                                                SLVSH62 – NOVEMBER 2023

where
•    D is the duty cycle
•    ΔIL(P-P) is the inductor ripple current
The duty cycle can be estimated by Equation 3.

               VIN u K
      D    1
               VOUT                                                                                                      (3)

where
•    VOUT is the output voltage of the boost converter
•    VIN is the input voltage of the boost converter
•    η is the efficiency of the converter, use 90% for most applications

Copyright © 2023 Texas Instruments Incorporated                                                    Submit Document Feedback    11

## Page 12 (2361 chars)

SLVSH62 – NOVEMBER 2023                                                                                                     www.ti.com

The peak-to-peak inductor ripple current is calculated by Equation 4.

                VIN u D
     'IL P P
                L u fSW                                                                                                         (4)

where
•    L is the inductance value of the inductor
•    fSW is the switching frequency
•    D is the duty cycle
•    VIN is the input voltage of the boost converter
7.3.5 Pass-Through Operation
When the input voltage is higher than the setting output voltage, the output voltage is higher than the target
regulation voltage, the device works in pass-through mode. When the output voltage is 101% of the setting
target voltage, the TPS61033-Q1 stops switching and fully turns on the high-side PMOS FET. The output voltage
is the input voltage minus the voltage drop across the DCR of the inductor and the RDS(on) of the PMOS FET.
When the output voltage drops below the 97% of the setting target voltage as the input voltage declines or the
load current increases, the TPS61033-Q1 resumes switching again to regulate the output voltage.
7.3.6 Power Good Indicator
The TPS61033-Q1 integrates a power good indicator to simplify sequencing and supervision. The power-good
output consists of an open-drain NMOS, requiring an external pullup resistor connect to a suitable voltage
supply. The PG pin goes high with a typical 1.3 ms delay time after VOUT is between 93% (typical) and 107%
(typical) of the target output voltage. When the output voltage is out of the target output voltage window, the PG
pin immediately goes low with a 33 μs deglitch filter delay. This deglitch filter also prevents any false pulldown of
the PGOOD due to transients. When EN is pulled low, the PG pin is also forced low with a 33 μs deglitch filter
delay. If not used, the PG pin can be left floating or connected to GND.
7.3.7 Implement Output Discharge by PG function
The purpose of the output discharge function is to ensure a defined down-ramp of the output voltage and to let
the output voltage close to 0 V quickly when the device is being disabled. TPS61033-Q1 can implement output
discharge function by PG function that requires a RDummy resistor connected between PG pin and Vout pin. PG
is an open drain NMOS architecture with up to 50 mA current capability, the PG pin becomes logic high when the
output voltage reaches the target value, so the dummy load resistor does not lead any power loss during normal
operation. When the EN pin gets low, the TPS61033-Q1 is disabled and meanwhile the PG pin gets low with a
typical 33μs glitch time (tglitch). With PG pin keep low, the RDummy works as a dummy load to discharge output
voltage. Changing RDummy can adjust the output discharge rate.

                                  L1
                                                                      Output             Output voltage
                                                                     Voltage             discharge from RDummy
                 C1

                           VIN           SW
                                                                                                                 time
                                        VOUT
                           GND
                                                                C2
                                                  R1

                                          FB                            PG
                           MODE
                                                  R2   RDummy                  tglitch
                           EN             PG
                                                                        EN
                                                                                                                 time

                             Figure 7-1. Implement Output Discharge by PG function

12    Submit Document Feedback                                                             Copyright © 2023 Texas Instruments Incorporated

## Page 13 (3133 chars)

www.ti.com                                                                                                SLVSH62 – NOVEMBER 2023

7.3.8 Spread Spectrum Frequency Modulation
The TPS61033-Q1 provides a spread spectrum feature which reduces the EMI of the power supply over a
wide frequency range. The device uses a triangle jitter to spread the switching frequency with ±6% of normal
frequency. The frequency of the triangle jitter is typically 11KHz.
7.3.9 Overvoltage Protection
The TPS61033-Q1 has an output overvoltage protection (OVP) to protect the device if the external feedback
resistor divider is wrongly populated. When the output voltage is above 5.75 V typically, the device stops
switching. Once the output voltage falls 0.1 V below the OVP threshold, the device resumes operating again.
7.3.10 Output Short-to-Ground Protection
The TPS61033-Q1 starts to limit the output current when the output voltage is below 1.8 V. The lower the
output voltage reaches, the smaller the output current is. When the VOUT pin is short to ground, and the output
voltage becomes less than 0.4 V, the output current is limited to approximately 330 mA. Once the short circuit is
released, the TPS61033-Q1 goes through the soft start-up again to the regulated output voltage.
7.3.11 Thermal Shutdown
The TPS61033-Q1 goes into thermal shutdown once the junction temperature exceeds 170°C. When the
junction temperature drops below the thermal shutdown recovery temperature, typically 155°C, the device starts
operating again.
7.4 Device Functional Modes
TPS61033-Q1 has two optional modes in light load by configuring the MODE pin: auto PFM mode and forced
PWM to balance the efficiency and noise immunity in light load.
7.4.1 PWM Mode
The TPS61033-Q1 uses a quasi-constant 2.4-MHz frequency pulse width modulation (PWM) at moderate to
heavy load current. Based on the input voltage to output voltage ratio, a circuit predicts the required on-time. At
the beginning of the switching cycle, the NMOS switching FET. The input voltage is applied across the inductor
and the inductor current ramps up. In this phase, the output capacitor is discharged by the load current. When
the on-time expires, the main switch NMOS FET is turned off, and the rectifier PMOS FET is turned on. The
inductor transfers its stored energy to replenish the output capacitor and supply the load. The inductor current
declines because the output voltage is higher than the input voltage. When the inductor current hits the valley
current threshold determined by the output of the error amplifier, the next switching cycle starts again.
The TPS61033-Q1 has a built-in compensation circuit that can accommodate a wide range of input voltage,
output voltage, inductor value, and output capacitor value for stable operation.
7.4.2 Power-Save Mode
The TPS61033-Q1 integrates a power-save mode with PFM to improve efficiency at light load. When the load
current decreases, the inductor valley current set by the output of the error amplifier no longer regulates the
output voltage. When the inductor valley current hits the low limit, the output voltage exceeds the setting voltage
as the load current decreases further. When the FB voltage hits the PFM reference voltage, the TPS61033-Q1
goes into the power-save mode. In the power-save mode, when the FB voltage rises and hits the PFM reference
voltage, the device continues switching for several cycles because of the delay time of the internal comparator
— then it stops switching. The load is supplied by the output capacitor, and the output voltage declines. When
the FB voltage falls below the PFM reference voltage, after the delay time of the comparator, the device starts
switching again to ramp up the output voltage.

Copyright © 2023 Texas Instruments Incorporated                                                    Submit Document Feedback   13

## Page 14 (208 chars)

SLVSH62 – NOVEMBER 2023                                                                                                  www.ti.com

                                 Output
                                 Voltage

                                    PFM mode at light load

                                                                                 1.01 x VOUT_NOM

                                                                                        VOUT_NOM

                                                              PWM mode at heavy load

                            Figure 7-2. Output Voltage in PWM Mode and PFM Mode

14    Submit Document Feedback                                                          Copyright © 2023 Texas Instruments Incorporated

## Page 15 (1488 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 15.]

www.ti.com                                                                                                           SLVSH62 – NOVEMBER 2023

8 Application and Implementation
                                                                      Note
       Information in the following applications sections is not part of the TI component specification,
       and TI does not warrant its accuracy or completeness. TI’s customers are responsible for
       determining suitability of components for their purposes, as well as validating and testing their design
       implementation to confirm system functionality.

8.1 Application Information
The TPS61033-Q1 is a synchronous boost converter designed to operate from an input voltage supply range
between 1.8 V and 5.5 V with a 5.5-A (typical) valley switch current limit. The TPS61033-Q1 typically operates
at a quasi-constant 2.4-MHz frequency PWM at moderate-to-heavy load currents. At light load currents, the
TPS61033-Q1 converter operates in power-save mode with PFM to achieve high efficiency over the entire load
current range.
8.2 Typical Application
The TPS61033-Q1 provides a power supply solution for portable devices powered by batteries. With 5.5-A
(typical) switch current capability, the TPS61033-Q1 can output 5 V and 2 A with 3.3V input voltage.
                                                                      L1

                                                                    0.47 µH
                                 C1

                                                            VIN                    SW

                                                            GND                  VOUT
                                                                                                                     C2
                                   PWM                                                             R3      R1
                   PFM
                                                            MODE                    PG

                                                            EN                      FB
                                   ON
                                                                                                           R2
                   OFF

                                                      Figure 8-1. 5-V Boost Converter

8.2.1 Design Requirements
The design parameters are listed in Table 8-1.
                                                       Table 8-1. Design Parameters
                               PARAMETERS                                                               VALUES
                                Input voltage                                                      3.0 V to 4.35 V
                               Output voltage                                                            5V
                               Output current                                                            2.0 A

8.2.2 Detailed Design Procedure
8.2.2.1 Setting the Output Voltage
The output voltage is set by an external resistor divider (R1, R2 in Figure 8-1). When the output voltage is
regulated, the typical voltage at the FB pin is VREF. Thus the resistor divider is determined by Equation 5.

Copyright © 2023 Texas Instruments Incorporated                                                            Submit Document Feedback      15

## Page 16 (2004 chars)

SLVSH62 – NOVEMBER 2023                                                                                                www.ti.com

        §V            ·
     R1 ¨ OUT        1¸ u R2
        © VREF        ¹                                                                                                    (5)

where
•    VOUT is the regulated output voltage
•    VREF is the internal reference voltage at the FB pin
For the best accuracy, keep R2 smaller than 300 kΩ to ensure the current flowing through R2 is at least 100
times larger than the FB pin leakage current. Changing R2 towards a lower value increases the immunity against
noise injection. Changing the R2 towards a higher value reduces the quiescent current for achieving highest
efficiency at low load currents.
8.2.2.2 Inductor Selection
Because the selection of the inductor affects steady-state operation, transient behavior, and loop stability.
The inductor is the most important component in power regulator design. There are three important inductor
specifications, inductor value, saturation current, and dc resistance (DCR).
The TPS61033-Q1 is designed to work with inductor values between 0.37 µH and 2.9 µH. Follow Equation 6 to
Equation 8 to calculate the inductor peak current for the application. To calculate the current in the worst case,
use the minimum input voltage, maximum output voltage, and maximum load current of the application. To have
enough design margins, choose the inductor value with –30% tolerances, and low power-conversion efficiency
for the calculation.
In a boost regulator, the inductor dc current can be calculated by Equation 6.

               VOUT u IOUT
     IL DC
                 VIN u K                                                                                                   (6)

where
•    VOUT is the output voltage of the boost converter
•    IOUT is the output current of the boost converter
•    VIN is the input voltage of the boost converter
•    η is the power conversion efficiency, use 90% for most applications
The inductor ripple current is calculated by Equation 7.

                 VIN u D
     'IL P P
                 L u fSW                                                                                                   (7)

where
•    D is the duty cycle, which can be calculated by Equation 3
•    L is the inductance value of the inductor
•    fSW is the switching frequency
•    VIN is the input voltage of the boost converter
Therefore, the inductor peak current is calculated by Equation 8.

                     'IL P P
     IL P    IL DC
                           2                                                                                               (8)

Normally, it is advisable to work with an inductor peak-to-peak current of less than 40% of the average inductor
current for maximum output current. A smaller ripple from a larger valued inductor reduces the magnetic
hysteresis losses in the inductor and EMI. But in the same way, load transient response time is increased. The

16    Submit Document Feedback                                                        Copyright © 2023 Texas Instruments Incorporated

## Page 17 (2818 chars)

www.ti.com                                                                                                         SLVSH62 – NOVEMBER 2023

saturation current of the inductor must be higher than the calculated peak inductor current. Table 8-2 lists the
recommended inductors for the TPS61033-Q1.
                                    Table 8-2. Recommended Inductors for the TPS61033-Q1
                       (1)                    DCR MAX        SATURATION CURRENT
      PART NUMBER                 L (µH)                                                    SIZE (LxWxH)                  VENDOR
                                                (mΩ)                 (A)
      XGL4020-471MEC               0.47            5.1                 6.1                    4 x 4 x 2.1                  Coilcraft
      XGL4020-102MEC                 1             9.0                 3.8                    4 x 4 x 2.1                  Coilcraft

(1)    See Third-party Products disclaimer

8.2.2.3 Output Capacitor Selection
The output capacitor is mainly selected to meet the requirements for output ripple and loop stability. The ripple
voltage is related to capacitor capacitance and its equivalent series resistance (ESR). Assuming a ceramic
capacitor with zero ESR, the minimum capacitance needed for a given ripple voltage can be calculated by
Equation 9.

                  IOUT u DMAX
      COUT
                 fSW u VRIPPLE                                                                                                         (9)

where
•     DMAX is the maximum switching duty cycle
•     VRIPPLE is the peak-to-peak output ripple voltage
•     IOUT is the maximum output current
•     fSW is the switching frequency
The ESR impact on the output ripple must be considered if tantalum or aluminum electrolytic capacitors are
used. The output peak-to-peak ripple voltage caused by the ESR of the output capacitors can be calculated by
Equation 10.

      VRIPPLE(ESR)           IL(P) u RESR                                                                                         (10)

Take care when evaluating the derating of a ceramic capacitor under dc bias voltage, aging, and ac signal. For
example, the dc bias voltage can significantly reduce capacitance. A ceramic capacitor can lose more than 50%
of its capacitance at its rated voltage. Therefore, always leave margin on the voltage rating to ensure adequate
capacitance at the required output voltage. Increasing the output capacitor makes the output ripple voltage
smaller in PWM mode.
TI recommends using the X5R or X7R ceramic output capacitor in the range of 4-μF to 1000-μF effective
capacitance, using 10-μF effective capacitance when output current is lower than 1 A and 20-μF when output
current is higher than 1 A. The output capacitor affects the small signal control loop stability of the boost
regulator. If the output capacitor is below the range, the boost regulator can potentially become unstable.
Increasing the output capacitor makes the output ripple voltage smaller in PWM mode.
8.2.2.4 Input Capacitor Selection
Multilayer X5R or X7R ceramic capacitors are excellent choices for the input decoupling of the step-up converter
as they have extremely low ESR and are available in small footprints. Input capacitors must be located as close
as possible to the device. While a 10-μF input capacitor is sufficient for most applications, larger values may
be used to reduce input current ripple without limitations. Take care when using only ceramic input capacitors.
When a ceramic capacitor is used at the input and the power is being supplied through long wires, a load
step at the output can induce ringing at the VIN pin. This ringing can couple to the output and be mistaken as
loop instability or even damage the part. In this circumstance, place additional bulk capacitance (tantalum or
aluminum electrolytic capacitor) between ceramic input capacitor and the power source to reduce ringing that
can occur between the inductance of the power source leads and ceramic input capacitor.

Copyright © 2023 Texas Instruments Incorporated                                                             Submit Document Feedback         17

## Page 18 (876 chars, 12 embedded images)

SLVSH62 – NOVEMBER 2023                                                                                                                   www.ti.com

8.2.3 Application Curves

          Vout(5V o set)                                                             Vout(5V o set)
            40mV/div                                                                   100mV/div

          Inductor Current
               1A/div                                                               Inductor Current
                                                                                       500mA/div

                SW
               2V/div                                                                     SW
                                                                                         2V/div

                             Time Scale: 200ns/div                                                      Time Scale: 10μs/div

                         VIN = 3.3 V, VOUT = 5 V, IOUT = 2 A                                    VIN = 3.3 V, VOUT = 5 V, IOUT = 100 mA

     Figure 8-2. Switching Waveform at Heavy Load                              Figure 8-3. Switching Waveform at Light Load

            EN
         2.0V/div                                                                     EN
                                                                                   2.0V/div

                                                                                     Vout
           Vout
                                                                                   2.0V/div
         2.0V/div

      Inductor Current
           2A/div                                                               Inductor Current
                                                                                     2A/div

                               Time Scale: 200 s/div                                                    Time Scale: 5 s/div

                 VIN = 3.3 V, VOUT = 5 V, 2.5-Ω resistance load                              VIN = 3.3 V, VOUT = 5 V, 2.5-Ω resistance load

                 Figure 8-4. Start-up Waveform                                            Figure 8-5. Shutdown Waveform

                                                                                 Vout (5V o set)
      Vout (5V o set)                                                              500mV/div
        500mV/div

                                                                                     Vin
                                                                                    1V/div

      Output Current
       500mA/div

                              Time Scale: 50μs/div
                                                                                                       Time Scale: 200μs/div

       VIN = 3.3 V, VOUT = 5 V, IOUT = 1 A to 2 A with 20-μs slew rate            VIN = 2.7 V to 4.5 V with 20-μs slew rate, VOUT = 5 V, IOUT = 2
                                                                                                                 A
                    Figure 8-6. Load Transient
                                                                                                Figure 8-7. Line Transient

18    Submit Document Feedback                                                                           Copyright © 2023 Texas Instruments Incorporated

## Page 19 (2109 chars, 8 embedded images)

www.ti.com                                                                                                                  SLVSH62 – NOVEMBER 2023

      Vout (5V o set)                                                                Vin
        100mV/div                                                                   2V/div

                                                                               Vout (5V o set)
                                                                                 100mV/div
      Output Current
       500mA/div
                                                                               Inductor Current
                                                                                    2A/div
                              Time Scale: 500us/div                                                   Time Scale: 5ms/div

             VIN = 3.3 V, VOUT = 5 V, IOUT = 50 mA to 2 A Sweep                        VIN = 1 V to 4.5 V Sweep, VOUT = 5 V, IOUT = 1 A

                       Figure 8-8. Load Sweep                                                    Figure 8-9. Line Sweep

          Vout
         2V/div
                                                                                   SW
                                                                                  2V/div

          SW
         2V/div                                                                   Vout
                                                                                 2V/div

      Inductor Current                                                       Inductor Current
           2A/div                                                                 2A/div

                             Time Scale: 2 s/div                                                    Time Scale: 200 s/div

                         VIN = 3.3 V, VOUT = 5 V, IOUT = 2 A                                     VIN = 3.3 V, VOUT = 5 V, IOUT = 2 A

       Figure 8-10. Output Short Protection (Entry)                          Figure 8-11. Output Short Protection (Recover)

8.3 Power Supply Recommendations
The device is designed to operate from an input voltage supply range between 1.8 V to 5.5 V. This input supply
must be well regulated. If the input supply is located more than a few inches from the converter, additional bulk
capacitance may be required in addition to the ceramic bypass capacitors. A typical choice is a tantalum or
aluminum electrolytic capacitor with a value of 100 µF. Output current of the input power supply must be rated
according to the supply voltage, output voltage, and output current of the TPS61033-Q1.
8.4 Layout
8.4.1 Layout Guidelines
As for all switching power supplies, especially those running at high switching frequency and high currents,
layout is an important design step. If the layout is not carefully done, the regulator suffers from instability and
noise problems. To maximize efficiency, switch rise and fall time are very fast. To prevent radiation of high
frequency noise (for example, EMI), proper layout of the high-frequency switching path is essential. Minimize
the length and area of all traces connected to the SW pin, and always use a ground plane under the switching
regulator to minimize interplane coupling. The input capacitor needs not only to be close to the VIN pin, but also
to the GND pin in order to reduce input supply ripple.
The most critical current path for all boost converters is from the switching FET, through the rectifier FET, then
the output capacitors, and back to ground of the switching FET. This high current path contains nanosecond rise
and fall time and must be kept as short as possible. Therefore, the output capacitor not only must be close to the
VOUT pin, but also to the GND pin to reduce the overshoot at the SW pin and VOUT pin.
For better thermal performance, TI suggest to make copper polygon connected with each pin bigger.

Copyright © 2023 Texas Instruments Incorporated                                                                  Submit Document Feedback       19

## Page 20 (237 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 20.]

SLVSH62 – NOVEMBER 2023                                                                                               www.ti.com

8.4.2 Layout Example

            VIN

                                                                                                  VOUT
       GND Input cap
                                    VIN                     VOUT

                                    EN                      SW                                   Output caps
                            PWM
               PFM
                                  MODE                      GND

                                    PG                      FB

                                                                                                      GND
                                 VOUT

                                     Blue line represents
                                   trace on bottom layer
                                          Figure 8-12. Layout Example

20    Submit Document Feedback                                                       Copyright © 2023 Texas Instruments Incorporated

## Page 21 (843 chars)

www.ti.com                                                                                                SLVSH62 – NOVEMBER 2023

8.4.3 Thermal Considerations
Restrict the maximum IC junction temperature to 125°C under normal operating conditions. Calculate the
maximum allowable dissipation, PD(max), and keep the actual power dissipation less than or equal to PD(max).
The maximum-power-dissipation limit is determined using Equation 11.

                   125 TA
      PD max
                     RTJA                                                                                               (11)

where
•    TA is the maximum ambient temperature for the application
•    RθJA is the junction-to-ambient thermal resistance given in Section 8.4.3
The TPS61033-Q1 comes in a SOT583 package. The real junction-to-ambient thermal resistance of the package
greatly depends on the PCB type, layout. Using larger and thicker PCB copper for the power pads (GND, SW,
and VOUT) to enhance the thermal performance. Using more vias connects the ground plate on the top layer
and bottom layer around the IC without solder mask also improves the thermal capability.

Copyright © 2023 Texas Instruments Incorporated                                                    Submit Document Feedback    21

## Page 22 (2151 chars, 1 embedded images)

SLVSH62 – NOVEMBER 2023                                                                                                       www.ti.com

9 Device and Documentation Support
9.1 Device Support
9.1.1 Third-Party Products Disclaimer
TI'S PUBLICATION OF INFORMATION REGARDING THIRD-PARTY PRODUCTS OR SERVICES DOES NOT
CONSTITUTE AN ENDORSEMENT REGARDING THE SUITABILITY OF SUCH PRODUCTS OR SERVICES
OR A WARRANTY, REPRESENTATION OR ENDORSEMENT OF SUCH PRODUCTS OR SERVICES, EITHER
ALONE OR IN COMBINATION WITH ANY TI PRODUCT OR SERVICE.
9.2 Receiving Notification of Documentation Updates
To receive notification of documentation updates, navigate to the device product folder on ti.com. Click on
Notifications to register and receive a weekly digest of any product information that has changed. For change
details, review the revision history included in any revised document.
9.3 Support Resources
TI E2E™ support forums are an engineer's go-to source for fast, verified answers and design help — straight
from the experts. Search existing answers or ask your own question to get the quick design help you need.
Linked content is provided "AS IS" by the respective contributors. They do not constitute TI specifications and do
not necessarily reflect TI's views; see TI's Terms of Use.
9.4 Trademarks
TI E2E™ is a trademark of Texas Instruments.
All trademarks are the property of their respective owners.
9.5 Electrostatic Discharge Caution
                This integrated circuit can be damaged by ESD. Texas Instruments recommends that all integrated circuits be handled
                with appropriate precautions. Failure to observe proper handling and installation procedures can cause damage.
                ESD damage can range from subtle performance degradation to complete device failure. Precision integrated circuits may
                be more susceptible to damage because very small parametric changes could cause the device not to meet its published
                specifications.

9.6 Glossary
 TI Glossary        This glossary lists and explains terms, acronyms, and definitions.

10 Revision History
NOTE: Page numbers for previous revisions may differ from page numbers in the current version.
             DATE                           REVISION                                             NOTES
        November 2023                            *                                            Initial Release

11 Mechanical, Packaging, and Orderable Information
The following pages include mechanical, packaging, and orderable information. This information is the most
current data available for the designated devices. This data is subject to change without notice and revision of
this document. For browser-based versions of this data sheet, refer to the left-hand navigation.

22    Submit Document Feedback                                                               Copyright © 2023 Texas Instruments Incorporated

## Page 23 (2978 chars)

                                                                                                                                                                      PACKAGE OPTION ADDENDUM

       www.ti.com                                                                                                                                                                                                    31-Oct-2025

PACKAGING INFORMATION

       Orderable part number          Status     Material type      Package | Pins      Package qty | Carrier        RoHS             Lead finish/              MSL rating/               Op temp (°C)          Part marking
                                        (1)            (2)                                                             (3)            Ball material             Peak reflow                                           (6)
                                                                                                                                            (4)                      (5)

       TPS610333QDRLRQ1               Active      Production      SOT-5X3 (DRL) | 8      4000 | LARGE T&R             Yes              Call TI | Sn        Level-1-260C-UNLIM              -40 to 125               0333Q
      TPS610333QDRLRQ1.A              Active      Production      SOT-5X3 (DRL) | 8      4000 | LARGE T&R             Yes                  SN              Level-1-260C-UNLIM              -40 to 125               0333Q
        TPS61033QDRLRQ1               Active      Production      SOT-5X3 (DRL) | 8      4000 | LARGE T&R             Yes              Call TI | Sn        Level-1-260C-UNLIM              -40 to 125               033Q
       TPS61033QDRLRQ1.A              Active      Production      SOT-5X3 (DRL) | 8      4000 | LARGE T&R             Yes                  SN              Level-1-260C-UNLIM              -40 to 125               033Q

(1)
      Status: For more details on status, see our product life cycle.

(2)
   Material type: When designated, preproduction parts are prototypes/experimental devices, and are not yet approved or released for full production. Testing and final process, including without limitation quality assurance,
reliability performance testing, and/or process qualification, may not yet be complete, and this item is subject to further changes or possible discontinuation. If available for ordering, purchases will be subject to an additional
waiver at checkout, and are intended for early internal evaluation purposes only. These items are sold without warranties of any kind.

(3)
      RoHS values: Yes, No, RoHS Exempt. See the TI RoHS Statement for additional information and value definition.

(4)
   Lead finish/Ball material: Parts may have multiple material finish options. Finish options are separated by a vertical ruled line. Lead finish/Ball material values may wrap to two lines if the finish value exceeds the maximum
column width.

(5)
  MSL rating/Peak reflow: The moisture sensitivity level ratings and peak solder (reflow) temperatures. In the event that a part has multiple moisture sensitivity ratings, only the lowest level per JEDEC standards is shown.
Refer to the shipping label for the actual reflow temperature that will be used to mount the part to the printed circuit board.

(6)
      Part marking: There may be an additional marking, which relates to the logo, the lot trace code information, or the environmental category of the part.

Multiple part markings will be inside parentheses. Only one part marking contained in parentheses and separated by a "~" will appear on a part. If a line is indented then it is a continuation of the previous line and the two
combined represent the entire part marking for that device.

Important Information and Disclaimer:The information provided on this page represents TI's knowledge and belief as of the date that it is provided. TI bases its knowledge and belief on information provided by third parties, and
makes no representation or warranty as to the accuracy of such information. Efforts are underway to better integrate information from third parties. TI has taken and continues to take reasonable steps to provide representative
and accurate information but may not have conducted destructive testing or chemical analysis on incoming materials and chemicals. TI and TI suppliers consider certain information to be proprietary, and thus CAS numbers
and other limited information may not be available for release.

In no event shall TI's liability arising out of such information exceed the total purchase price of the TI part(s) at issue in this document sold by TI to Customer on an annual basis.

OTHER QUALIFIED VERSIONS OF TPS61033-Q1, TPS610333-Q1 :

                                                                                                          Addendum-Page 1

## Page 24 (151 chars)

                                                                     PACKAGE OPTION ADDENDUM

   www.ti.com                                                                          31-Oct-2025

• Catalog : TPS61033, TPS610333

NOTE: Qualified Version Definitions:

       • Catalog - TI's standard catalog product

                                                   Addendum-Page 2

## Page 25 (727 chars)

                                                                                PACKAGE MATERIALS INFORMATION

www.ti.com                                                                                                                                           5-Dec-2023

TAPE AND REEL INFORMATION

       REEL DIMENSIONS                                                                       TAPE DIMENSIONS
                                                                                        K0         P1

                                                                                                                          B0 W
                                          Reel
                                        Diameter
                                                                                     Cavity             A0
                                                                 A0   Dimension designed to accommodate the component width
                                                                 B0   Dimension designed to accommodate the component length
                                                                 K0   Dimension designed to accommodate the component thickness
                                                                 W    Overall width of the carrier tape
                                                                 P1   Pitch between successive cavity centers

                                         Reel Width (W1)
                              QUADRANT ASSIGNMENTS FOR PIN 1 ORIENTATION IN TAPE

                                                                                                         Sprocket Holes

                                                   Q1       Q2          Q1    Q2

                                                   Q3       Q4          Q3    Q4                    User Direction of Feed

                                                             Pocket Quadrants

*All dimensions are nominal
             Device           Package Package Pins               SPQ       Reel   Reel   A0                     B0         K0     P1     W     Pin1
                               Type Drawing                              Diameter Width (mm)                   (mm)       (mm)   (mm)   (mm) Quadrant
                                                                           (mm) W1 (mm)
  TPS610333QDRLRQ1            SOT-5X3     DRL           8        4000        180.0           8.4        2.75    1.9       0.8    4.0    8.0     Q3
   TPS61033QDRLRQ1            SOT-5X3     DRL           8        4000        180.0           8.4        2.75    1.9       0.8    4.0    8.0     Q3

                                                                       Pack Materials-Page 1

## Page 26 (282 chars)

                                                                PACKAGE MATERIALS INFORMATION

www.ti.com                                                                                                              5-Dec-2023

 TAPE AND REEL BOX DIMENSIONS

                                                               Width (mm)
                                                                              H

                      W                                   L

*All dimensions are nominal
             Device           Package Type   Package Drawing   Pins         SPQ    Length (mm)   Width (mm)   Height (mm)
  TPS610333QDRLRQ1              SOT-5X3           DRL           8           4000      210.0        185.0         35.0
   TPS61033QDRLRQ1              SOT-5X3           DRL           8           4000      210.0        185.0         35.0

                                                        Pack Materials-Page 2

## Page 27 (597 chars, 1 embedded images)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 27.]

                                                                                                                PACKAGE OUTLINE
 DRL0008A                                                           SCALE 8.000
                                                                                                           SOT-5X3 - 0.6 mm max height
                                                                                                                        PLASTIC SMALL OUTLINE

                                                    1.3
                                        B
                                                    1.1
                                                                                          A
                              PIN 1
                           ID AREA

                                        1
                                                                                   8

                             6X 0.5

                                                                                        2.2
                      2X 1.5
                                                                                        2.0
                                                                                       NOTE 3

                                                                                   5
                                        4
                        0.27
                      8X
                        0.17
               0.1     C A B                        1.7                                                                  0.05
                                                                                                             2X 0 -10
                                                    1.5                                                                  0.00
               0.05
                                                                                       2X 4 -15

                       0.6 MAX                                                                C

                                                                                                  SEATING PLANE
                            0.18
                            0.08                                                                  0.05 C
                                                   SYMM
                                  0.4
                               8X
                                  0.2

                                SYMM

                                                                                                                                4224486/G 11/2024
NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing
   per ASME Y14.5M.
2. This drawing is subject to change without notice.
3. This dimension does not include mold flash, protrusions, or gate burrs. Mold flash, interlead flash, protrusions, or gate burrs shall not
   exceed 0.15 mm per side.
4.Reference JEDEC Registration MO-293, Variation UDAD

                                                                                  www.ti.com

## Page 28 (602 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 28.]

                                                                                  EXAMPLE BOARD LAYOUT
 DRL0008A                                                                              SOT-5X3 - 0.6 mm max height
                                                                                                           PLASTIC SMALL OUTLINE

                                               8X (0.67)
                                                                  SYMM

                                8X (0.3)   1                                                  8

                                                                                                  SYMM

                               6X (0.5)

                                                                                              5
                                           4

                           (R0.05) TYP
                                                                  (1.48)

                                                    LAND PATTERN EXAMPLE
                                                       EXPOSED METAL SHOWN
                                                            SCALE:30X

                   0.05 MAX                                                0.05 MIN
                   AROUND                                                  AROUND

                 EXPOSED                                                   EXPOSED
                   METAL                                                     METAL

                 SOLDER MASK                        METAL                  METAL UNDER                     SOLDER MASK
                 OPENING                                                   SOLDER MASK                     OPENING
                                NON SOLDER MASK                                          SOLDER MASK
                                    DEFINED                                                DEFINED
                                  (PREFERRED)

                                                       SOLDERMASK DETAILS

                                                                                                                 4224486/G 11/2024

NOTES: (continued)

5. Publication IPC-7351 may have alternate designs.
6. Solder mask tolerances between and around signal pads can vary based on board fabrication site.
7. Land pattern design aligns to IPC-610, Bottom Termination Component (BTC) solder joint inspection criteria.

                                                                  www.ti.com

## Page 29 (413 chars)

                                                                               EXAMPLE STENCIL DESIGN
 DRL0008A                                                                             SOT-5X3 - 0.6 mm max height
                                                                                                           PLASTIC SMALL OUTLINE

                                                 8X (0.67)
                                                                   SYMM

                                 8X (0.3)   1                                                   8

                                                                                                    SYMM

                                 6X (0.5)

                                                                                                5
                                            4

                            (R0.05) TYP
                                                                   (1.48)

                                                     SOLDER PASTE EXAMPLE
                                                     BASED ON 0.1 mm THICK STENCIL
                                                              SCALE:30X

                                                                                                                  4224486/G 11/2024

NOTES: (continued)

8. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate
   design recommendations.
9. Board assembly site may have different recommendations for stencil design.

                                                                  www.ti.com

## Page 30 (1746 chars)

                                         IMPORTANT NOTICE AND DISCLAIMER
TI PROVIDES TECHNICAL AND RELIABILITY DATA (INCLUDING DATASHEETS), DESIGN RESOURCES (INCLUDING REFERENCE
DESIGNS), APPLICATION OR OTHER DESIGN ADVICE, WEB TOOLS, SAFETY INFORMATION, AND OTHER RESOURCES “AS IS”
AND WITH ALL FAULTS, AND DISCLAIMS ALL WARRANTIES, EXPRESS AND IMPLIED, INCLUDING WITHOUT LIMITATION ANY
IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE OR NON-INFRINGEMENT OF THIRD
PARTY INTELLECTUAL PROPERTY RIGHTS.
These resources are intended for skilled developers designing with TI products. You are solely responsible for (1) selecting the appropriate
TI products for your application, (2) designing, validating and testing your application, and (3) ensuring your application meets applicable
standards, and any other safety, security, regulatory or other requirements.
These resources are subject to change without notice. TI grants you permission to use these resources only for development of an
application that uses the TI products described in the resource. Other reproduction and display of these resources is prohibited. No license
is granted to any other TI intellectual property right or to any third party intellectual property right. TI disclaims responsibility for, and you fully
indemnify TI and its representatives against any claims, damages, costs, losses, and liabilities arising out of your use of these resources.
TI’s products are provided subject to TI’s Terms of Sale, TI’s General Quality Guidelines, or other applicable terms available either on
ti.com or provided in conjunction with such TI products. TI’s provision of these resources does not expand or otherwise alter TI’s applicable
warranties or warranty disclaimers for TI products. Unless TI explicitly designates a product as custom or customer-specified, TI products
are standard, catalog, general purpose devices.
TI objects to and rejects any additional or different terms you may propose.
IMPORTANT NOTICE

                                                Copyright © 2025, Texas Instruments Incorporated
                                                                Last updated 10/2025
