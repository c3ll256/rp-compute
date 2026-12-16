---
source_pdf: "c138714-datasheet.pdf"
sha256: "5e0efc27442229a70c536b57cb9b2efb42d27e795749153f2dfc6982bfe76ee3"
title: "TPDxE05U06 适用于超高速（最高可达 6Gbps）接口的单通道、4 通道、6 通道静电放电 (ESD) 保护器件 datasheet (Rev. O)"
supplier_code: "C138714"
language: mixed
pages: 56
text_pages: 54
scanned: false
parser: poppler-layout@1.1
---

# TPDxE05U06 适用于超高速（最高可达 6Gbps）接口的单通道、4 通道、6 通道静电放电 (ESD) 保护器件 datasheet (Rev. O)

> Language: `mixed` · Pages: 56 (54 with text). Read pin tables and specifications directly from this Markdown; inspect schematics, curves, and mechanical package drawings with `pdf.render_pages` (use `region` for 300 DPI crop zoom).

## Document Outline

- p.1 · L79 — 1 特性
- p.1 · L79 — 2 应用
- p.1 · L79 — 3 说明
- p.2 · L160 — Table of Contents
- p.3 · L187 — 4 Pin Configuration and Functions
- p.6 · L302 — 5 Specifications
  - p.6 · L302 — Absolute Maximum Ratings
  - p.6 · L302 — 5.1 ESD Ratings—JEDEC Specification
  - p.6 · L302 — 5.2 ESD Ratings—IEC Specification
  - p.6 · L302 — Recommended Operating Conditions
  - p.7 · L370 — 5.3 Thermal Information
  - p.7 · L370 — 5.4 Electrical Characteristics
  - p.8 · L441 — 5.5 Typical Characteristics
- p.10 · L575 — 6 Detailed Description
  - p.10 · L575 — 6.1 Overview
  - p.10 · L575 — 6.2 Functional Block Diagram
  - p.11 · L609 — 6.3 Feature Description
    - p.11 · L609 — 6.3.1 ±15-kV IEC61000-4-2 Level 4 ESD Protection
    - p.11 · L609 — 6.3.2 IEC61000-4-4 EFT Protection
    - p.11 · L609 — 6.3.3 IEC61000-4-5 Surge Protection
    - p.11 · L609 — 6.3.4 I/O Capacitance
    - p.11 · L609 — 6.3.5 DC Breakdown Voltage
    - p.11 · L609 — 6.3.6 Ultra-Low Leakage Current
    - p.11 · L609 — 6.3.7 Low ESD Clamping Voltage
    - p.11 · L609 — 6.3.8 Industrial Temperature Range
    - p.11 · L609 — 6.3.9 Easy Flow-Through Routing
  - p.11 · L609 — 6.4 Device Functional Modes
- p.12 · L651 — 7 Application and Implementation
  - p.12 · L651 — 7.1 Application Information
  - p.12 · L651 — 7.2 Typical Applications
    - p.12 · L651 — 7.2.1 HDMI 2.0 Application
      - p.13 · L729 — 7.2.1.1 Design Requirements
      - p.13 · L729 — 7.2.1.2 Detailed Design Procedure
      - p.13 · L729 — 7.2.1.2.1 Signal Range on Pin 1, 2, 4, or 5
      - p.13 · L729 — 7.2.1.3 Application Curves
    - p.14 · L760 — 7.2.2 HDMI 2.0 Application
      - p.15 · L812 — 7.2.2.1 Design Requirements
      - p.15 · L812 — 7.2.2.2 Detailed Design Procedure
      - p.15 · L812 — 7.2.2.2.1 Signal Range
      - p.15 · L812 — 7.2.2.2.2 Operating Frequency
      - p.15 · L812 — 7.2.2.3 Application Curves
  - p.15 · L812 — 7.3 Power Supply Recommendations
  - p.15 · L812 — 7.4 Layout
    - p.15 · L812 — 7.4.1 Layout Guidelines
    - p.15 · L812 — 7.4.2 Layout Example
      - p.15 · L812 — 7.4.2.1 TPD4E05U06 Layout Example
      - p.17 · L871 — 7.4.2.2 TPD1E05U06 Layout Example
- p.18 · L893 — 8 Device and Documentation Support
  - p.18 · L893 — 8.1 Documentation Support
    - p.18 · L893 — 8.1.1 Related Documentation
  - p.18 · L893 — 8.2 接收文档更新通知
  - p.18 · L893 — 8.3 支持资源
  - p.18 · L893 — 8.4 Trademarks
  - p.18 · L893 — 8.5 静电放电警告
  - p.18 · L893 — 8.6 术语表
- p.18 · L893 — 9 Revision History
- p.19 · L943 — 10 Mechanical, Packaging, and Orderable Information
  - p.19 · L943 — 10.1 Tape and Reel Information
  - p.21 · L1010 — 10.2 Mechanical Data

## Page 1 (991 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 1.]

                                                                                                                       参考文献

                                                                             ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

TPDxE05U06 适用于超高速（最高可达 6Gbps）接口的单通道、4 通道、6 通道
                 静电放电 (ESD) 保护器件
1 特性                                                               3 说明
• IEC 61000-4-2 4 级 ESD 保护                                         TPDxE05U06 是基于单向瞬态电压抑制器 (TVS) 的静
  – ±12kV 接触放电                                                     电放电 (ESD) 保护二极管产品系列，具有超低电容。
  – ±15kV 空气间隙放电                                                   每个器件的 ESD 冲击消散值高于 IEC 61000-4-2 国际
• IEC 61000-4-4 EFT 保护                                             标准规定的最高水平。TPDxE05U06 超低负载电容特
  – 80A (5/50ns)                                                   性使得该器件非常适合保护任何高速信号引脚。
• IEC 61000-4-5 浪涌保护                                               TPDxE05U06 的 典 型 应 用 包 括 HDMI 1.4b 、 HDMI
  – 2.5A (8/20µs)                                                  2.0 、 USB 3.0 、 MHL 、 LVDS 、 DisplayPort 、 PCI-
• IO 电容 0.42pF 至 0.5pF（典型值）                                        Express® 、eSata 和 V-by-One® HS 中的高速信号
• 直流击穿电压为 6.5V（最小值）                                                线。
• 超低漏电流为 10nA（最大值）
                                                                                         器件信息
• 低 ESD 钳位电压                                                                                                   封装(1)
                                                                           器件型号       通道数
• 工业级温度范围：-40°C 至 +125°C
                                                                                                           DPY（X1SON，2）
• 简易直通布线封装                                                         TPD1E05U06         单通道                  DYA（SOD-523，
• 业界通用的 SOD-523 封装                                                                                         2）
  (1.60mm × 0.80mm × 0.65mm)
                                                                                                           DQA（USON，
                                                                   TPD4E05U06         4 通道
                                                                                                           10）
2 应用
                                                                   TPD6E05U06         6 通道                 RVZ（USON，14）
•   HDMI 1.4b
•   HDMI 2.0                                                       (1)   有关更多信息，请参阅节 10。
•   USB 3.0
•   MHL
•   LVDS 接口
•   DisplayPort
•   PCI-express®
•   eSata 接口
•   V-by-One® HS
                                    TPD4E05U06     1
                                                   2

                                         GND
                                                   4
                                                   5
                                         GND
                                      3        8

                       D0+                                           D1+        D1-       D2+        D2-
                       D0-

    HDMI Controller
                       D1+

                                                       Connector
                       D1-

                       D2+

                       D2-
                                                                                                             GND
                      CLK+
                                                                                TPD4E05U06 功能方框图
                      CLK-
                                    TPD4E05U06     1
                                                   2
                                      GND
                                                   4
                                                   5
                                      GND
                                     3     8

                                  简化原理图

                      本资源的原文使用英文撰写。 为方便起见，TI 提供了译文；由于翻译过程中可能使用了自动化工具，TI 不保证译文的准确性。 为确认
                      准确性，请务必访问 ti.com 参考最新的英文版本（控制文档）。

## Page 2 (2552 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 2.]

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                                                                 www.ti.com.cn

                                                                         Table of Contents
1 特性................................................................................... 1   7 Application and Implementation.................................. 12
2 应用................................................................................... 1     7.1 Application Information............................................. 12
3 说明................................................................................... 1     7.2 Typical Applications.................................................. 12
4 Pin Configuration and Functions...................................3                         7.3 Power Supply Recommendations.............................15
5 Specifications.................................................................. 6          7.4 Layout....................................................................... 15
  Absolute Maximum Ratings.............................................. 6                  8 Device and Documentation Support............................18
  5.1 ESD Ratings—JEDEC Specification...........................6                             8.1 Documentation Support............................................ 18
  5.2 ESD Ratings—IEC Specification................................ 6                         8.2 接收文档更新通知..................................................... 18
  Recommended Operating Conditions...............................6                            8.3 支持资源....................................................................18
  5.3 Thermal Information....................................................7                8.4 Trademarks............................................................... 18
  5.4 Electrical Characteristics.............................................7                8.5 静电放电警告............................................................ 18
  5.5 Typical Characteristics................................................ 8               8.6 术语表....................................................................... 18
6 Detailed Description......................................................10              9 Revision History............................................................ 18
  6.1 Overview................................................................... 10        10 Mechanical, Packaging, and Orderable
  6.2 Functional Block Diagram......................................... 10                    Information.................................................................... 19
  6.3 Feature Description...................................................11                10.1 Tape and Reel Information......................................19
  6.4 Device Functional Modes..........................................11                     10.2 Mechanical Data..................................................... 21

2       提交文档反馈                                                                                                             Copyright © 2024 Texas Instruments Incorporated

## Page 3 (400 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 3.]

www.ti.com.cn                                                                         ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

4 Pin Configuration and Functions

                                     I/O                                           ID Area

                                      1

                                                                                      1                               2
                                      2

                                    GND

       图 4-1. DPY Package 2-Pin X1SON (Top View)                              图 4-2. DYA Package 2-Pin SOD-523 (Top View)

                                           表 4-1. Pin Functions TPD1E05U06 DPY and DYA
               PIN
                                      TYPE(1)                                         DESCRIPTION
       NAME            NO.
 GND                     2            Ground       Ground; Connect to ground
 I/O                     1                 I/O     ESD protected channel(2)

(1)    I = input, O = output
(2)    Place as close to the connector as possible.

Copyright © 2024 Texas Instruments Incorporated                                                                   提交文档反馈           3

## Page 4 (534 chars)

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                                      www.ti.com.cn

                                                            D1+    1          10   NC

                                                            D1–    2           9   NC

                                                            GND    3           8   GND

                                                            D2+    4           7   NC

                                                            D2–    5           6   NC

                                            图 4-3. DQA Package 10-Pin USON (Top View)

                                                 表 4-2. Pin Functions TPD4E05U06 DQA
                 PIN
                                       TYPE(1)                                            DESCRIPTION
         NAME            NO.
    D1+                   1              I/O       ESD protected channel(2)
    D1–                   2              I/O       ESD protected channel(2)
    D2+                   4              I/O       ESD protected channel(2)
    D2–                   5              I/O       ESD protected channel(2)
    GND                   3
                                       Ground      Ground; Connect to ground
    GND                   8
    NC                    6
    NC                    7
                                          —        Not connected; Used for optional straight-through routing. Can be left floating or grounded
    NC                    9
    NC                    10

(1)       I = input, O = output
(2)       Place as close to the connector as possible.

4         提交文档反馈                                                                                      Copyright © 2024 Texas Instruments Incorporated

## Page 5 (620 chars)

www.ti.com.cn                                                                              ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

                                                         NC     1                   14   D1+

                                                         NC     2                   13   D1–

                                                         NC     3                   12   D2+

                                                         NC     4                   11   D2–

                                                        GND     5                   10   GND

                                                         NC     6                   9    D3+

                                                         NC     7                   8    D3–

                                             图 4-4. RVZ Package 14-Pin USON (Top View)

                                                  表 4-3. Pin Functions TPD6E05U06 RVZ
               PIN
                                      TYPE(1)                                              DESCRIPTION
 NAME                  NO.
 D1+                    14               I/O        ESD protected channel(2)
 D1–                    13               I/O        ESD protected channel(2)
 D2+                    12               I/O        ESD protected channel(2)
 D2–                    11               I/O        ESD protected channel(2)
 D3+                     9               I/O        ESD protected channel(2)
 D3–                     8               I/O        ESD protected channel(2)
 GND                     5
                                      Ground        Ground; Connect to ground
 GND                    10
 NC                      1
 NC                      2
 NC                      3
                                         —          Not connected; Used for optional straight-through routing. Can be left floating or grounded
 NC                      4
 NC                      6
 NC                      7

(1)    I = input, O = output
(2)    Place as close to the connector as possible.

Copyright © 2024 Texas Instruments Incorporated                                                                               提交文档反馈              5

## Page 6 (1873 chars)

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                                        www.ti.com.cn

5 Specifications
Absolute Maximum Ratings
over operating free-air temperature range (unless otherwise noted) (1)
                                                                                   MIN                         MAX                UNIT
    Electrical Fast Transient
    (2) (3)                        IEC 61000-4-4 (5/50ns)                                                         80                  A

                                   IEC 61000-4-5 Current
                                                                                                                 2.5                  A
                                   (8/20us)
    Peak Pulse (2) (3)
                                   IEC 61000-4-5 Power
                                                                                                                  40                  W
                                   (8/20us)
                                   Ambient Operating
    TA                                                                              -40                          125                  °C
                                   Temperature
    Tstg                           Storage Temperature                              -65                          155                  °C

(1)           Stresses beyond those listed under Absolute Maximum Ratings may cause permanent damage to the device. These are stress ratings
              only, which do not imply functional operation of the device at these or any other conditions beyond those indicated under
              Recommended Operating Conditions. Exposure to absolute-maximum-rated conditions for extended periods may affect device
              reliability.
(2)           Voltages are with respect to GND unless otherwise noted.
(3)           Measured at 25℃

5.1 ESD Ratings—JEDEC Specification
                                                                                                                             VALUE             UNIT
                                                                    Human body model (HBM), per ANSI/ESDA/
                                                                                                                             ±4000              V
                                                                    JEDEC JS-001 (1)
    V(ESD)          Electrostatic discharge – DPY, DQA, and RVZ
                                                                    Charged device model (CDM), per JEDEC
                                                                                                                             ±1500              V
                                                                    specification JESD22-C101 (2)
                                                                    Human body model (HBM), per ANSI/ESDA/
                                                                                                                             ±2500              V
                                                                    JEDEC JS-001
    V(ESD)          Electrostatic discharge – DYA
                                                                    Charged device model (CDM), per JEDEC
                                                                                                                             ±1000              V
                                                                    specification JS-002

(1)           JEDEC document JEP155 states that 500-V HBM allows safe manufacturing with a standard ESD control process. Manufacturing with
              less than 500-V HBM is possible with the necessary precautions. Pins listed as ±4000 V may actually have higher performance.
(2)           JEDEC document JEP157 states that 250-V CDM allows safe manufacturing with a standard ESD control process. Manufacturing with
              less than 250-V CDM is possible with the necessary precautions. Pins listed as ±1500 V may actually have higher performance.

5.2 ESD Ratings—IEC Specification
                                                                                                                             VALUE             UNIT
                                                                    IEC 61000-4-2 contact discharge                          ±12000
    V(ESD)          Electrostatic discharge                                                                                                     V
                                                                    IEC 61000-4-2 air-gap discharge                          ±15000

Recommended Operating Conditions
over operating free-air temperature range (unless otherwise noted)
                                                                      MIN                  NOM                      MAX               UNIT
    VIO                       Input pin voltage                         0                                              5.5                 V
                              Operating free-air
    TA                                                                -40                                              125                °C
                              temperature

6             提交文档反馈                                                                                  Copyright © 2024 Texas Instruments Incorporated

## Page 7 (1748 chars)

www.ti.com.cn                                                                                      ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

5.3 Thermal Information
                                                                             TPD1E05U06                     TPD4E05U06          TPD6E05U06
                     THERMAL METRIC (1)                         DPY (X1SON)           DYA (SOD523)          DQA (USON)          RVZ (USON)           UNIT
                                                                  2 PINS                  2 PINS             10 PINS             14 PINS
 RθJA         Junction-to-ambient thermal resistance               697.3                  772.1                327                197.9              °C/W
 RθJC(top)    Junction-to-case (top) thermal resistance             471                   444.6               189.5                119.1             °C/W
 RθJB         Junction-to-board thermal resistance                 575.9                  540.4               257.7                92.6              °C/W

 ΨJT          Junction-to-top characterization parameter           175.7                  159.9                60.9                 22               °C/W

 ΨJB          Junction-to-board characterization parameter         575.1                  533.9                257                 91.6              °C/W

(1)      For more information about traditional and new thermal metrics, see the Semiconductor and IC Package Thermal Metrics application
         report.

5.4 Electrical Characteristics
over operating free-air temperature range (unless otherwise noted)
                             PARAMETER                                               TEST CONDITION                      MIN       TYP        MAX UNIT
 INPUT - OUTPUT RESISTANCE
 VRWM        Reverse stand-off voltage                             IIO < 10 µA                                                                 5.5     V
 VBR         Break-down voltage                                    IIO = 1 mA                                             6.5                  8.5     V
                                                                   IPP    = 1 A, TLP, from I/O to GND (1)                             10
                                                                   IPP = 5 A, TLP, from I/O to GND (1)                                14
 VClamp Clamp voltage                                                                                                                                  V
                                                                   IPP    = 1 A, TLP, from GND to I/O (1)                                 3
                                                                   IPP = 5 A, TLP, from GND to I/O (1)                                    7
 ILEAK       Leakage current                                       VIO = 2.5 V                                                     0.01        10     nA
                                                                   I/O to GND (2)                                                    0.8
                                 DPY package
                                                                   GND to I/O (2)                                                    0.8
                                                                   I/O to GND (2)                                                    0.8
                                 DYA package
             Dynamic                                               GND to I/O (2)                                                    0.7
 RDYN                                                                                                                                                 Ω
             resistance                                            I/O to GND (2)                                                    0.8
                                 DQA package
                                                                   GND to I/O (2)                                                    0.8
                                                                   I/O to GND (2)                                                    0.8
                                 RVZ package
                                                                   GND to I/O (2)                                                    0.8
 CAPACITANCE
                                                                                                       TPD1E05U06
                                                                                                       DPY                         0.42
                                                                                                       package
                                                                                                       TPD1E05U06
                                                                                                       DYA                         0.42
                                                                   VIO = 2.5 V; ƒ = 1 MHz , I/O to     package
 CL          Line capacitance (3)                                                                                                                     pF
                                                                   GND                                 TPD4E05U06
                                                                                                       DQA                           0.5
                                                                                                       package
                                                                                                       TPD6E05U06
                                                                                                       RVZ                         0.47
                                                                                                       package
 Δ CIO-                                                            GND Pin = 0 V, f = 1 MHz, VBIAS = 2.5 V,
             Variation of input capacitance                                                                                        0.05       0.07    pF
 TO-GND                                                            Channel x pin to GND – channel y pin to GND
 CCROS                                                             GND Pin = 0 V, f = 1 MHz, VBIAS = 2.5 V,
             Channel to channel input capacitance                                                                                  0.01       0.06    pF
 S                                                                 between channel pins

(1)      Transition line pulse with 100 ns width, 200 ps rise time.
(2)      Extraction of RDYN using least squares fit of TLP characteristics between I = 10 A and I = 20 A.
(3)      Capacitance data is taken at 25°C.

Copyright © 2024 Texas Instruments Incorporated                                                                                      提交文档反馈                 7

## Page 8 (708 chars)

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                                                                                                                           www.ti.com.cn

5.5 Typical Characteristics
                          1.0                                                                                                     3.5                                                                                                50
                                                                                                                                                                    Current
                          0.8                                                                                                                                       Power                                                            45
                                                                                                                                  3.0
                          0.6                                                                                                                                                                                                        40
                          0.4                                                                                                     2.5                                                                                                35

      Current (mA)                                                                                                  Current (A)                                                                                                            Power (W)
                          0.2                                                                                                                                                                                                        30
                                                                                                                                  2.0
                          0.0                                                                                                                                                                                                        25
                                                                                                                                  1.5
                     ±0.2                                                                                                                                                                                                            20
                     ±0.4                                                                                                         1.0                                                                                                15
                     ±0.6                                                                                                                                                                                                            10
                                                                                                                                  0.5
                     ±0.8                                                                                                                                                                                                            5
                     ±1.0                                                                                                         0.0                                                                                                0
                                ±2    ±1       0   1    2        3    4   5         6    7    8        9    10                                        ±5       0     5    10    15   20      25     30        35   40    45     50
                                                                 Voltage (V)                                C001                                                                     Time ( s)                                                         C002

                                     图 5-1. DC Voltage Sweep I-V Curve                                                                          图 5-2. Surge Curve (tp = 8/20 μs), Pin IO to GND
                          35                                                                                                                          25

                          30
                                                                                                                                                      20
                          25

                          20

            Current (A)                                                                                                                 Current (A)
                                                                                                                                                      15
                          15

                          10                                                                                                                          10

                           5
                                                                                                                                                       5
                           0

                          ±5                                                                                                                           0
                                0          5       10       15       20        25        30       35        40                                             0               5           10                15             20               25
                                                                 Voltage (V)                                 C003                                                                         Voltage (V)                                     C008

                                     图 5-3. Positive TLP Plot IO to GND                                                                                            图 5-4. Negative TLP Plot IO to GND
                     300                                                                                                                              80

                                                                                                                                                      70
                     250
                                                                                                                                                      60

                     200                                                                                                                              50

      Current (pA)                                                                                                                Voltage (V)
                                                                                                                                                      40
                     150
                                                                                                                                                      30

                     100                                                                                                                              20

                                                                                                                                                      10
                          50
                                                                                                                                                       0

                           0                                                                                                                     ±10
                               ±40     ±20         0    20           40    60           80    100          120                                             0         25        50    75       100        125       150        175        200
                                                            Temperature (ƒC)                                 C004                                                                           Time (ns)                                     C005

                                      图 5-5. Leakage vs Temperature                                                                                                      图 5-6. 8-kV IEC Waveform

8    提交文档反馈                                                                                                                                                                     Copyright © 2024 Texas Instruments Incorporated

## Page 9 (560 chars)

www.ti.com.cn                                                                                                                                     ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

5.5 Typical Characteristics (continued)
                                   10                                                                                                         0
                                    0                                                                                                        ±1
                                                                                                                                             ±2
                              ±10
                                                                                                                                             ±3

                                                                                                            Insertion Loss (dB)
                              ±20
                                                                                                                                             ±4

       Voltage (V)
                              ±30                                                                                                            ±5
                              ±40                                                                                                            ±6
                              ±50                                                                                                            ±7
                                                                                                                                             ±8
                              ±60
                                                                                                                                             ±9
                              ±70                                                                                                      ±10
                              ±80                                                                                                      ±11
                              ±90                                                                                                      ±12
                                        0     25        50   75     100       125   150     175     200                                   100k             1M      10M      100M     1G
                                                                                                                                                                                    1000M    10G
                                                                                                                                                                                            10000M
                                                                  Time (ns)                          C006                                                          Frequency (Hz)              C007

                                               图 5-7. –8-kV IEC Waveform                                                                              图 5-8. TPD1E05U06 Insertion Loss

                                    0                                                                                                         0

                                   ±1                                                                                                        ±1

             Insertion Loss (dB)                                                                                       Insertion Loss (dB)
                                   ±2                                                                                                        ±2

                                   ±3                                                                                                        ±3

                                   ±4                                                                                                        ±4

                                   ±5                                                                                                        ±5

                                   ±6                                                                                                        ±6
                                     100k          1M        10M          100M       1G
                                                                                    1000M          10G
                                                                                                  10000M                                       100k        1M      10M      100M     1G
                                                                                                                                                                                    1000M    10G
                                                                                                                                                                                            10000M
                                                             Frequency (Hz)                         C009                                                           Frequency (Hz)              C010

                                            图 5-9. TPD4E05U06 Insertion Loss                                                                      图 5-10. TPD6E05U06 Insertion Loss

Copyright © 2024 Texas Instruments Incorporated                                                                                                                                     提交文档反馈            9

## Page 10 (631 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 10.]

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                   www.ti.com.cn

6 Detailed Description
6.1 Overview
The TPDxE05U06 is a family of unidirectional Transient Voltage Suppressor (TVS) based Electrostatic
Discharge (ESD) protection diodes with ultra-low capacitance. Each device can dissipate ESD strikes above the
maximum level specified by the IEC 61000-4-2 international standard. The TPDxE05U06 ultra-low loading
capacitance makes the device an excellent choice for protecting any high-speed signal pins.
6.2 Functional Block Diagram

                                                  I/O

                                                         GND

                                       图 6-1. TPD1E05U06 Block Diagram

                                 D1+        D1-         D2+          D2-

                                                                           GND

                                       图 6-2. TPD4E05U06 Block Diagram

                     D1+         D1-        D2+         D2-                      D3+           D3-

                                                               GND

                                       图 6-3. TPD6E05U06 Block Diagram

10   提交文档反馈                                                                        Copyright © 2024 Texas Instruments Incorporated

## Page 11 (2091 chars)

www.ti.com.cn                                                                    ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

6.3 Feature Description
The TPDxE05U06 is a family of unidirectional Transient Voltage Suppressor (TVS) Electrostatic Discharge
(ESD) protection diodes with ultra-low capacitance. Each device can dissipate ESD strikes above the maximum
level specified by the IEC 61000-4-2 international standard. The TPDxE05U06s ultra-low loading capacitance
makes it and excellent choice for protecting any high-speed signal pins.
6.3.1 ±15-kV IEC61000-4-2 Level 4 ESD Protection
The I/O pins can withstand ESD events up to ±12-kV contact and ±15-kV air. An ESD-surge clamp diverts the
current to ground.
6.3.2 IEC61000-4-4 EFT Protection
The I/O pins can withstand an electrical fast transient burst of up to 80 A (5/50 ns waveform, 4 kV with 50-Ω
impedance). An ESD-surge clamp diverts the current to ground. This has been validated on the TPD4E05U06
only.
6.3.3 IEC61000-4-5 Surge Protection
The I/O pins can withstand surge events up to 2.5 A and 40 W (8/20 µs waveform). An ESD-surge clamp diverts
this current to ground.
6.3.4 I/O Capacitance
The capacitance between each I/O pin to ground is 0.42 pF (TPD1E05U06), 0.5 pF (TPD4E05U06) or 0.47 pF
(TPD6E05U06). These devices support data rates up to 6 Gbps.
6.3.5 DC Breakdown Voltage
The DC breakdown voltage of each I/O pin is a minimum of 6.5V, which protects sensitive equipment from
surges above the reverse standoff voltage of 5.5V.
6.3.6 Ultra-Low Leakage Current
The I/O pins feature an ultra-low leakage current of 10 nA (maximum) with a bias of 2.5 V.
6.3.7 Low ESD Clamping Voltage
The I/O pins feature an ESD clamp that is capable of clamping the voltage to 10 V (IPP = 1 A).
6.3.8 Industrial Temperature Range
This device features an industrial operating range of –40°C to +125°C.
6.3.9 Easy Flow-Through Routing
The layout of this device makes it simple and easy to add protection to an existing layout. The packages offers
flow-through routing, requiring minimal modification to an existing layout.
6.4 Device Functional Modes
The TPDxE05U06 is a passive integrated circuit that triggers when voltages are above VBR or below the lower
diodes Vf (–0.6 V). During ESD events, voltages as high as ±15 kV (air) can be directed to ground via the
internal diode network. When the voltages on the protected line fall below the trigger levels of TPDxE05U06
(usually within 10s of nano-seconds) the device reverts to passive.

Copyright © 2024 Texas Instruments Incorporated                                                              提交文档反馈          11

## Page 12 (1080 chars)

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                                              www.ti.com.cn

7 Application and Implementation
                                                                                          备注
                 以下应用部分中的信息不属于 TI 器件规格的范围，TI 不担保其准确性和完整性。TI 的客 户应负责确定
                 器件是否适用于其应用。客户应验证并测试其设计，以确保系统功能。

7.1 Application Information
The TPDxE05U06 is a diode type TVS which is typically used to provide a path to ground for dissipating ESD
events on hi-speed signal lines between a human interface connector and a system. As the current from ESD
passes through the TVS, only a small voltage drop is present across the diode. This is the voltage presented to
the protected IC. The low RDYN of the triggered TVS holds this voltage, VCLAMP, to a safe level for the protected
IC.
7.2 Typical Applications
7.2.1 HDMI 2.0 Application
                                                                     TPD4E05U06DQA
                                                              D2+                                      D2+
                                                                           1                    10
                         HOT PLUG 1                           D2-                                      D2-
                                                                           2                     9
                                        UTI_CON
                            UTILITY 2
                                                                           3                     8
                          TMDS D2+ 3                          D1+
                                                                           4                     7
                                                                                                       D1+                           5V Source
                         TMDS_GND 4
                                                              D1-                                      D1-
                                                                           5                     6
                          TMDS D2- 5

                          TMDS D1+ 6
                                                                     TPD4E05U06DQA
                         TMDS_GND 7

     HDMI Connector
                                                              D0+          1                           D0+
                                                                                                10
                          TMDS D1- 8
                                                              D0-                                      D0-
                                                                            2                    9
                          TMDS D0+ 9
                                                                            3                    8
                        TMDS_GND 10
                                                              CLK+                                     CLK+
                                                                           4                     7
                          TMDS D0- 11
                                                              CLK-                                     CLK-
                                                                            5                    6
                        TMDS CLK+ 12

                        TMDS_GND 13
                                                                          TPD5S116YFF
                        TMDS CLK- 14
                                                                                                                                HDMI Controller
                              CEC 15                                 CEC_CON                    CEC_SYS

                                                                                                SCL_SYS
                      DDC/CEC GND 16                                 SCL_CON
                              SCL 17                                 SDA_CON                    SDA_SYS

                              SDA 18                                                                 VCCA
                                                                     EN

                             P 5V0 19                                5V_CON                      5V_SYS

                              GND 20                                 HPD_CON                    HPD_SYS

                                                     0.1 µF               UTI_CON              GND            0.1 µF

                                                                                UTI_CON

                                                                图 7-1. HDMI 2.0 Schematic

12              提交文档反馈                                                                                        Copyright © 2024 Texas Instruments Incorporated

## Page 13 (975 chars, 6 embedded images)

www.ti.com.cn                                                                    ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

7.2.1.1 Design Requirements
For this design example, the two TPD4E05U06 devices, and a TPD5S116 are being used in an HDMI 2.0
application. This provides a complete port protection scheme.
Given the HDMI 2.0 application, the parameters listed in 表 7-1 are known.
                                                        表 7-1. Design Parameters
                               DESIGN PARAMETER                                                    VALUE
                          Signal range on pins 1, 2, 4, or 5                                      0 V to 5 V
                                Operating frequency                                                3 GHz

7.2.1.2 Detailed Design Procedure
7.2.1.2.1 Signal Range on Pin 1, 2, 4, or 5
The TPD4E05U06 has 4 identical protection channels for signal lines. The symmetry of the device provides
flexibility when selecting which of the 4 I/O channels is going to protect which signal lines. Any I/O supports a
signal range of 0 to 5.5 V.
7.2.1.3 Application Curves

       图 7-2. 3.4-Gbps HDMI 1.4 TP1 Eye Diagram                          图 7-3. 3.4-Gbps HDMI 1.4 TP1 Eye Diagram
                   Unpopulated EVM                                                     TPD1E05U06

       图 7-4. 3.4-Gbps HDMI 1.4 TP1 Eye Diagram                          图 7-5. 3.4-Gbps HDMI 1.4 TP1 Eye Diagram
                     TPD4E05U06                                                        TPD6E05U06

       图 7-6. 6-Gbps HDMI 2.0 (TP1) Eye Diagram                          图 7-7. 6-Gbps HDMI 2.0 (TP1) Eye Diagram
                   Unpopulated EVM                                                     TPD1E05U06

Copyright © 2024 Texas Instruments Incorporated                                                                提交文档反馈          13

## Page 14 (405 chars, 2 embedded images)

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                                                              www.ti.com.cn

      图 7-8. 6-Gbps HDMI 2.0 (TP1) Eye Diagram                                                         图 7-9. 6-Gbps HDMI 2.0 (TP1) Eye Diagram
                    TPD4E05U06                                                                                       TPD6E05U06

7.2.2 HDMI 2.0 Application
                                                                 1
                                                TPD1E05U06                        1
                                                                     TPD1E05U06                    1
                                                                                      TPD1E05U06
                                                         GND
                                                                                                       TPD1E05U06
                                                                                                                    1

                                                     2                      GND
                                                                        2                    GND
                                                                                         2                    GND
                                                                                                          2
                                               D0+
                                               D0-

                        HDMI 2.0 Controller
                                               D1+

                                                                                                                                   Connector
                                               D1-

                                               D2+

                                               D2-
                                              CLK+

                                              CLK-
                                                                 1
                                                TPD1E05U06
                                                                                  1
                                                                     TPD1E05U06                    1
                                                                                      TPD1E05U06
                                                           GND
                                                                                                                    1
                                                                                                       TPD1E05U06
                                                         2                  GND
                                                                        2                    GND
                                                                                         2                 GND
                                                                                                          2

                                                                        图 7-10. HDMI 2.0 Schematic

14   提交文档反馈                                                                                                             Copyright © 2024 Texas Instruments Incorporated

## Page 15 (1553 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 15.]

www.ti.com.cn                                                                    ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

7.2.2.1 Design Requirements
For this design example, the TPD1E05U06 and the TPD5S116 are used to protect the data pairs and control
lines of the HDMI 2.0 connection. This provides full HDMI 2.0 port protection.
Given the HDMI 2.0 application, the following parameters in 表 7-2 are known.
                                                          表 7-2. Design Parameters
                                                  DESIGN PARAMETER               VALUE
                                              Signal range on data lines        0 V to 5 V
                                                   Operating frequency           3 GHz

7.2.2.2 Detailed Design Procedure
7.2.2.2.1 Signal Range
The TPD1E05U06 has 1 protection channel for signal lines, supporting a signal range of 0 V to 5.5 V.
7.2.2.2.2 Operating Frequency
The TPD1E05U06 has 0.42 pF of capacitance, which supports HDMI 2.0 data rates.
7.2.2.3 Application Curves

Refer to the 节 7.2.1.3 section.
7.3 Power Supply Recommendations
This device is a passive ESD protection device and there is no need to power it. Care must be taken to make
sure that the maximum voltage specifications for each line are not violated.
7.4 Layout
7.4.1 Layout Guidelines
• The optimum placement is as close to the connector as possible.
  – EMI during an ESD event can couple from the trace being struck to other nearby unprotected traces,
     resulting in early system failures.
  – The PCB designer needs to minimize the possibility of EMI coupling by keeping any unprotected traces
     away from the protected traces which are between the TVS and the connector.
• Route the protected traces as straight as possible.
• Eliminate any sharp corners on the protected traces between the TVS and the connector by using rounded
  corners with the largest radii possible.
  – Electric fields tend to build up on corners, increasing EMI coupling.
7.4.2 Layout Example
7.4.2.1 TPD4E05U06 Layout Example
This application is typical of an HDMI 1.4 layout.

Copyright © 2024 Texas Instruments Incorporated                                                              提交文档反馈          15

## Page 16 (215 chars)

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                  www.ti.com.cn

              VIA to GND Plane
               D2+                        D1+                         D0+                              Clk+
               D2-                        D1-                         D0-                              Clk-

            D1-      D1+      GND       D0-       D0+               D1-     D1+          GND        D0-        D0+

            NC       NC       GND       NC        NC                NC      NC           GND       NC          NC

                                              图 7-11. TPD4E05U06 Layout

16   提交文档反馈                                                                       Copyright © 2024 Texas Instruments Incorporated

## Page 17 (283 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 17.]

www.ti.com.cn                                                                       ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

7.4.2.2 TPD1E05U06 Layout Example
This application is typical of an HDMI 2.0 layout.

        VIA to GND Plane
                     D2+                           D1+                        D0+                           Clk+
                     D2-                           D1-                        D0-                           Clk-

         GND         I/O                   GND      I/O             GND       I/O
                                                                                                    GND      I/O

                             I/O          GND             I/O      GND                I/O         GND              I/O       GND

                                                    图 7-12. TPD1E05U06 Layout

Copyright © 2024 Texas Instruments Incorporated                                                                    提交文档反馈          17

## Page 18 (1642 chars, 1 embedded images)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 18.]

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                                            www.ti.com.cn

8 Device and Documentation Support
8.1 Documentation Support
8.1.1 Related Documentation
For related documentation, see the following:
• Texas Instruments, Reading and Understanding an ESD Protection data sheet
• Texas Instruments, ESD Layout Guide application reports
• Texas Instruments, TPD6E05U06RVZ EVM user's guide
• Texas Instruments, Picking ESD Diodes for Ultra High-Speed Data Lines application reports
• Texas Instruments, ESD PROTECTION DIODES EVM user's guide
• Texas Instruments, TPD1E05U06DPY EVM user's guide
• Texas Instruments, TPD4E05U06DQA EVM user's guide
• Texas Instruments, Generic ESD Evaluation Module user's guide
8.2 接收文档更新通知
要接收文档更新通知，请导航至 ti.com 上的器件产品文件夹。点击通知 进行注册，即可每周接收产品信息更改摘
要。有关更改的详细信息，请查看任何已修订文档中包含的修订历史记录。
8.3 支持资源
TI E2E™ 中文支持论坛是工程师的重要参考资料，可直接从专家处获得快速、经过验证的解答和设计帮助。搜索
现有解答或提出自己的问题，获得所需的快速设计帮助。
链接的内容由各个贡献者“按原样”提供。这些内容并不构成 TI 技术规范，并且不一定反映 TI 的观点；请参阅
TI 的使用条款。
8.4 Trademarks
TI E2E™ is a trademark of Texas Instruments.
PCI-express® and PCI-Express® are registered trademarks of PCI-SIG .
V-by-One® is a registered trademark of Thine Electronics, Inc.
所有商标均为其各自所有者的财产。
8.5 静电放电警告
                   静电放电 (ESD) 会损坏这个集成电路。德州仪器 (TI) 建议通过适当的预防措施处理所有集成电路。如果不遵守正确的处理
                   和安装程序，可能会损坏集成电路。
                   ESD 的损坏小至导致微小的性能降级，大至整个器件故障。精密的集成电路可能更容易受到损坏，这是因为非常细微的参
                   数更改都可能会导致器件与其发布的规格不相符。

8.6 术语表
 TI 术语表                  本术语表列出并解释了术语、首字母缩略词和定义。

9 Revision History
注：以前版本的页码可能与当前版本的页码不同
Changes from Revision N (February 2022) to Revision O (August 2024)                                                                                Page
• 更新了 器件信息 表..............................................................................................................................................1

Changes from Revision M (January 2017) to Revision N (February 2022)                                                                               Page
• 将 SOD-523 封装信息从封装尺寸 (0.8mm × 1.2mm) 更新为引线至引线尺寸 (1.60mm × 0.80mm × 0.65mm)..1

18    提交文档反馈                                                                                               Copyright © 2024 Texas Instruments Incorporated

## Page 19 (1276 chars)

www.ti.com.cn                                                                                          ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

10 Mechanical, Packaging, and Orderable Information
The following pages include mechanical, packaging, and orderable information. This information is the most
current data available for the designated devices. This data is subject to change without notice and revision of
this document. For browser-based versions of this data sheet, refer to the left-hand navigation.
10.1 Tape and Reel Information
                 REEL DIMENSIONS                                                                       TAPE DIMENSIONS
                                                                                                K0         P1

                                                                                                                                B0 W
                                                      Reel
                                                    Diameter
                                                                                              Cavity              A0
                                                                          A0   Dimension designed to accommodate the component width
                                                                          B0   Dimension designed to accommodate the component length
                                                                          K0   Dimension designed to accommodate the component thickness
                                                                          W    Overall width of the carrier tape
                                                                          P1   Pitch between successive cavity centers

                                                     Reel Width (W1)
                                         QUADRANT ASSIGNMENTS FOR PIN 1 ORIENTATION IN TAPE

                                                                                                                   Sprocket Holes

                                                               Q1    Q2         Q1       Q2

                                                               Q3    Q4         Q3       Q4                 User Direction of Feed

                                                                       Pocket Quadrants
                                                                      Reel        Reel
                       Package   Package                                                        A0           B0          K0          P1     W       Pin1
        Device                               Pins      SPQ          Diameter    Width W1
                        Type     Drawing                                                       (mm)         (mm)        (mm)        (mm)   (mm)   Quadrant
                                                                      (mm)       (mm)
   TPD1E05U06DPYR      X1SON       DPY        2        10000         180.0        8.4           0.67        1.15        0.46        2.0    8.0      Q2
   TPD1E05U06DPYT      X1SON       DPY        2         250          180.0        9.5           0.66        1.15        0.66        2.0    8.0      Q1
   TPD1E05U06DYAR      SOT-5X3     DYA        2        3000          178.0        9.5           0.5         1.94        0.73        2.0    8.0      Q1
   TPD4E05U06DQAR       USON       DQA       10        3000          180.0        8.4           1.2         2.7         0.63        4.0    8.0      Q1
   TPD6E05U06RVZR       USON       RVZ       14        3000          180.0        13.2          1.65        3.8         0.7         4.0    12.0     Q1
   TPD6E05U06RVZR       USON       RVZ       14        3000          178.0        13.5          1.6         3.75        0.7         4.0    12.0     Q1

Copyright © 2024 Texas Instruments Incorporated                                                                                            提交文档反馈            19

## Page 20 (460 chars)

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                    www.ti.com.cn

                        TAPE AND REEL BOX DIMENSIONS

                                                                                   Width (mm)
                                                                                                 H

                                       W                                      L

           Device            Package Type   Package Drawing   Pins    SPQ     Length (mm)       Width (mm)        Height (mm)
     TPD1E05U06DPYR             X1SON             DPY           2    10,000       210.000            185.000         35.000
     TPD1E05U06DPYT             X1SON             DPY           2     250          184.0              184.0           19.0
     TPD1E05U06DYAR            SOT-5X3            DYA           2    3000          210.0              200.0           42.0
     TPD4E05U06DQAR             USON              DQA          10    3000          210.0              185.0           35.0
     TPD6E05U06RVZR             USON              RVZ          14    3000          189.0              185.0           36.0
     TPD6E05U06RVZR             USON              RVZ          14    3000          184.0              184.0           19.0

20   提交文档反馈                                                                         Copyright © 2024 Texas Instruments Incorporated

## Page 21 (120 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 21.]

www.ti.com.cn                                                                    ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

10.2 Mechanical Data

Copyright © 2024 Texas Instruments Incorporated                                                              提交文档反馈          21

## Page 22 (102 chars)

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                 www.ti.com.cn

22   提交文档反馈                                                                      Copyright © 2024 Texas Instruments Incorporated

## Page 23 (677 chars, 1 embedded images)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 23.]

www.ti.com.cn                                                                                           ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

                                                                                                                 PACKAGE OUTLINE
             DYA0002A                                                                   SOT (SOD-523) - 0.77 mm max height
                                                                                                                         PLASTIC SMALL OUTLINE

                                                               1.7
                                                               1.5
                                     A                                PIN 1
                                                                      ID AREA

                                   0.85
                                   0.75                                             2
                                            1
                                  NOTE 3

                                                               1.3                           0.3                           0.7
                                             B                                          2X                                     TYP
                                                               1.1                           0.1                           0.5

                             0.77 MAX
                                                                                                   C

                                                                                                       SEATING PLANE

                                  0.15
                             2X                                                                        0.05 C
                                  0.08

                                                              SYMM

                                     SYMM

                                                                                                   0.35
                                                                                             2X
                                                                                                   0.25
                                                                                                     0.1    C A B
                                                                      0.4                            0.05
                                                                 2X
                                                                      0.2

                                                                                                                                 4224978/B 09/2021

            NOTES:

            1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing
               per ASME Y14.5M.
            2. This drawing is subject to change without notice.
            3. This dimension does not include mold flash, protrusions, or gate burrs. Mold flash, protrusions, or gate burrs shall not
               exceed 0.15 mm per side.
            4. Reference JEITA SC-79 registration except for package height

                                                                                www.ti.com

Copyright © 2024 Texas Instruments Incorporated                                                                                               提交文档反馈    23

## Page 24 (564 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 24.]

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                                          www.ti.com.cn

                                                                                          EXAMPLE BOARD LAYOUT
          DYA0002A                                                                   SOT (SOD-523) - 0.77 mm max height
                                                                                                                  PLASTIC SMALL OUTLINE

                                                                         SYMM
                                                  2X (0.67)                                                         (R0.05) TYP

                                           1                                                                  2   SYMM
                               2X (0.4)

                                                                          (1.48)

                                                              LAND PATTERN EXAMPLE
                                                                      SCALE:40X

                           0.05 MAX                                                0.05 MIN
                            AROUND                                                 AROUND

                          SOLDER MASK                         METAL                METAL UNDER                    SOLDER MASK
                          OPENING                                                  SOLDER MASK                    OPENING
                                          NON SOLDER MASK                                        SOLDER MASK
                                              DEFINED                                              DEFINED
                                            (PREFERRED)

                                                                SOLDERMASK DETAILS

                                                                                                                          4224978/B 09/2021

         NOTES: (continued)

         5. Publication IPC-7351 may have alternate designs.
         6. Solder mask tolerances between and around signal pads can vary based on board fabrication site.

                                                                          www.ti.com

24   提交文档反馈                                                                                               Copyright © 2024 Texas Instruments Incorporated

## Page 25 (512 chars)

www.ti.com.cn                                                                                    ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

                                                                                           EXAMPLE STENCIL DESIGN
             DYA0002A                                                                 SOT (SOD-523) - 0.77 mm max height
                                                                                                                       PLASTIC SMALL OUTLINE

                                                   2X (0.67)               SYMM
                                                                                                                      (R0.05) TYP

                                              1                                                                 2   SYMM
                                  2X (0.4)

                                                                            (1.48)

                                                               SOLDER PASTE EXAMPLE
                                                               BASED ON 0.1 mm THICK STENCIL
                                                                        SCALE:40X

                                                                                                                               4224978/B 09/2021

            NOTES: (continued)

            7. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate
               design recommendations.
            8. Board assembly site may have different recommendations for stencil design.

                                                                              www.ti.com

Copyright © 2024 Texas Instruments Incorporated                                                                                          提交文档反馈      25

## Page 26 (316 chars, 4 embedded images)

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                                 www.ti.com.cn

                                                                               GENERIC PACKAGE VIEW
             DQA 10                                                                 USON - 0.55 mm max height
             1 x 2.5, 0.5 mm pitch                                                        PLASTIC SMALL OUTLINE - NO LEAD

                            This image is a representation of the package family, actual package may vary.
                                          Refer to the product data sheet for package details.

                                                                                                                   4230320/A

                                                                 www.ti.com

26   提交文档反馈                                                                                   Copyright © 2024 Texas Instruments Incorporated

## Page 27 (538 chars, 1 embedded images)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 27.]

www.ti.com.cn                                                                                                           ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

                                                                                                                                PACKAGE OUTLINE
                 DQA0010A                                                             SCALE 6.000
                                                                                                                            USON - 0.55 mm max height
                                                                                                                                 PLASTIC SMALL OUTLINE - NO LEAD

                                                                   1.1          A
                                                 B
                                                                   0.9

                            PIN 1 INDEX AREA

                                                                                2.6
                                                                                2.4

                                          0.55 MAX                                                   C

                                                                                                          SEATING PLANE

                                                                                                         0.08 C                                  (0.13) TYP
                                                                                                                                    0.05
                                                                                                                                    0.00

                                                      5
                                                                           6

                                             4X 0.5

                                                                                 (R0.125)

                                        2X
                                         2

                                                                                                         0.45
                                                                                                    2X
                                                                                                         0.35
                                                                                                          0.1     C A       B
                                                                                                          0.05
                                                      1
                                                                           10

                                                                                                    0.25
                                                                                      8X
                                         PIN 1 ID                                                   0.15
                                      (OPTIONAL)                                                       0.1       C A    B
                                                                0.43
                                                          10X
                                                                0.30                                   0.05       C

                                                                                                                                                4220328/A 12/2015
                NOTES:

                1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing
                   per ASME Y14.5M.
                2. This drawing is subject to change without notice.

                                                                                        www.ti.com

Copyright © 2024 Texas Instruments Incorporated                                                                                                               提交文档反馈     27

## Page 28 (549 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 28.]

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                                                      www.ti.com.cn

                                                                                                EXAMPLE BOARD LAYOUT
             DQA0010A                                                                                   USON - 0.55 mm max height
                                                                                                                  PLASTIC SMALL OUTLINE - NO LEAD

                                                 10X (0.565)

                                                                1
                                                                                                  10

                                                 8X (0.2)

                                                      SYMM
                                                                                                       2X (0.4)

                                                     4X (0.5)

                                                                                                   6
                                                                5

                                               (R0.05) TYP                    SYMM

                                                                              (0.835)

                                                                    LAND PATTERN EXAMPLE
                                                                           SCALE:30X

                                                            0.07 MAX                                              0.07 MIN
                                                            ALL AROUND                                            ALL AROUND

                                   SOLDER MASK                        METAL             METAL UNDER                        SOLDER MASK
                                   OPENING                                              SOLDER MASK                        OPENING
                                               NON SOLDER MASK
                                                   DEFINED                                                  SOLDER MASK
                                                 (PREFERRED)                                                  DEFINED

                                                                       SOLDER MASK DETAILS

                                                                                                                                 4220328/A 12/2015

             NOTES: (continued)

             3. For more information, see Texas Instruments literature number SLUA271 (www.ti.com/lit/slua271).

                                                                                 www.ti.com

28   提交文档反馈                                                                                                          Copyright © 2024 Texas Instruments Incorporated

## Page 29 (532 chars)

www.ti.com.cn                                                                                         ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

                                                                                              EXAMPLE STENCIL DESIGN
                 DQA0010A                                                                               USON - 0.55 mm max height
                                                                                                                PLASTIC SMALL OUTLINE - NO LEAD

                                               10X (0.565)
                                                             1
                                                                                                          10

                                               8X (0.2)

                                                                                                                  METAL
                                                                                                                  TYP

                                                   SYMM
                                                                                                               2X (0.36)
                                                             3                                            8

                                                  4X (0.5)

                                                                                                          6
                                                             5

                                             (R0.05) TYP                         SYMM

                                                                                (0.835)

                                                                   SOLDER PASTE EXAMPLE
                                                                  BASED ON 0.1 mm THICK STENCIL

                                                                   EXPOSED PADS 3 & 8:
                                                   90% PRINTED SOLDER COVERAGE BY AREA UNDER PACKAGE
                                                                        SCALE:40X

                                                                                                                                  4220328/A 12/2015
                NOTES: (continued)

                4. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate
                   design recommendations.

                                                                                 www.ti.com

Copyright © 2024 Texas Instruments Incorporated                                                                                                 提交文档反馈      29

## Page 30 (542 chars, 1 embedded images)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 30.]

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                                                              www.ti.com.cn

                                                                                                                          PACKAGE OUTLINE
             DQA0010B                                                              SCALE 6.000
                                                                                                                       USON - 0.55 mm max height
                                                                                                                          PLASTIC SMALL OUTLINE - NO LEAD

                                                                1.1          A
                                             B
                                                                0.9

                                    PIN 1                                    2.6
                              INDEX AREA                                     2.4

                                        0.55 MAX                                                  C

                                                                                                       SEATING PLANE

                                                                                                      0.08 C                              (0.1) TYP
                                                               SYMM                                                          0.05
                                                                                                                             0.00

                                                   5
                                                                       6

                                        4X 0.5

                                   2X                                       SYMM
                                          0.35
                                    2
                                          0.25     3                    8
                                                                                                      0.45
                                                                                                      0.35
                                                                                                        0.1    C A B
                                     PIN 1 ID                                                           0.05    C
                                                   1
                                                                       10

                                                                                                 0.25
                                                                                   8X
                                                                                                 0.15
                                             (0.8)
                                                                                                   0.1     C A B
                                                            0.465                                  0.05     C
                                                       8X
                                                            0.265
                                                                                                                                         4230307/A 12/2023
             NOTES:

             1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing
                per ASME Y14.5M.
             2. This drawing is subject to change without notice.

                                                                                     www.ti.com

30   提交文档反馈                                                                                                                  Copyright © 2024 Texas Instruments Incorporated

## Page 31 (605 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 31.]

www.ti.com.cn                                                                                             ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

                                                                                                   EXAMPLE BOARD LAYOUT
                 DQA0010B                                                                                  USON - 0.55 mm max height
                                                                                                                     PLASTIC SMALL OUTLINE - NO LEAD

                                                                                 SYMM

                                                   10X (0.565)
                                                                   1
                                                                                                     10

                                                    8X (0.2)

                                                         SYMM
                                                                                                            (0.3) (0.4)
                                                                   3                                  8

                                                        ( 0.2)

                                                        4X (0.5)

                                                                                                      6
                                                                   5

                                                  (R0.05) TYP
                                                                                  (0.8)

                                                                                 (0.835)

                                                                       LAND PATTERN EXAMPLE
                                                                        EXPOSED METAL SHOWN
                                                                              SCALE:30X

                                                               0.07 MAX                                               0.07 MIN
                                                               ALL AROUND                                             ALL AROUND

                                      EXPOSED                                                EXPOSED
                                        METAL                                                  METAL

                                      SOLDER MASK                        METAL              METAL UNDER                       SOLDER MASK
                                      OPENING                                               SOLDER MASK                       OPENING
                                                  NON SOLDER MASK
                                                      DEFINED                                                  SOLDER MASK
                                                    (PREFERRED)                                                  DEFINED

                                                                          SOLDER MASK DETAILS

                                                                                                                                    4230307/A 12/2023

                NOTES: (continued)

                3. For more information, see Texas Instruments literature number SLUA271 (www.ti.com/lit/slua271).

                                                                                    www.ti.com

Copyright © 2024 Texas Instruments Incorporated                                                                                                提交文档反馈        31

## Page 32 (483 chars)

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                                                    www.ti.com.cn

                                                                                            EXAMPLE STENCIL DESIGN
             DQA0010B                                                                                USON - 0.55 mm max height
                                                                                                              PLASTIC SMALL OUTLINE - NO LEAD

                                                                               SYMM

                                             10X (0.565)

                                                           1                                            10

                                           8X (0.2)

                                                                                                             2X (0.6)

                                                 SYMM
                                                                                                              2X (0.3) 2X (0.4)
                                                           3                                            8

                                                4X (0.5)

                                                                                                        6
                                                           5

                                           (R0.05) TYP
                                                                                0.8
                                                                              (0.835)

                                                                 SOLDER PASTE EXAMPLE
                                                               BASED ON 0.1 mm THICK STENCIL
                                                                         SCALE:40X

                                                                                                                                  4230307/A 12/2023
             NOTES: (continued)

             4. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate
                design recommendations.

                                                                              www.ti.com

32   提交文档反馈                                                                                                        Copyright © 2024 Texas Instruments Incorporated

## Page 33 (509 chars, 1 embedded images)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 33.]

www.ti.com.cn                                                                                                               ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

                                                                                                                                     PACKAGE OUTLINE
                 DPY0002A                                                        SCALE 11.000
                                                                                                                            X1SON - 0.45 mm max height
                                                                                                                                     PLASTIC SMALL OUTLINE - NO LEAD

                                                                     1.1                                        B
                                               A
                                                                     0.9

                            PIN 1 INDEX AREA
                                                                                                                0.7
                                                                                                                0.5

                                     0.45
                                     0.30                                                                              C

                                                                                                                             SEATING PLANE
                                       0.05
                                       0.00                                                                                 0.08 C

                                                                     0.65

                                                   1                                                   2
                                                                                                       SYMM
                                                                                                                             0.55
                                                                                                                       2X
                                                                                                                             0.45
                                    PIN 1 ID                                                                          0.1       C A B
                                  OPTIONAL
                                  (45 X 0.1)

                                                                    SYMM
                                                                                                                0.3
                                                                                                           2X
                                                                                                                0.2
                                                                                                                 0.05        C A B

                                                                                                                                                    4224561/C 07/2024

                NOTES:

                1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing
                   per ASME Y14.5M
                2. This drawing is subject to change without notice.

                                                                                                www.ti.com

Copyright © 2024 Texas Instruments Incorporated                                                                                                                 提交文档反馈        33

## Page 34 (755 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 34.]

ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024                                                                                                                 www.ti.com.cn

                                                                                                    EXAMPLE BOARD LAYOUT
             DPY0002A                                                                                      X1SON - 0.45 mm max height
                                                                                                                    PLASTIC SMALL OUTLINE - NO LEAD

                                               2X (0.3)                          SYMM

                                                          1                                                   2

                                                                                                                  SYMM
                                              2X (0.5)

                                      (R0.05) TYP
                                                                                  (0.7)

                                                                   LAND PATTERN EXAMPLE
                                                                      EXPOSED METAL SHOWN
                                                                            SCALE:60X

                                     0.07 MAX                                                                             0.07 MIN
                                 ALL AROUND                                                                               ALL AROUND
                                                                   METAL EDGE
                                                                                                                          METAL UNDER
                                                                                           EXPOSED                        SOLDER MASK
                                                                                             METAL
                                    EXPOSED
                                      METAL                        SOLDER MASK                                             SOLDER MASK
                                                                   OPENING                                                 OPENING

                                              NON SOLDER MASK                                           SOLDER MASK
                                                  DEFINED                                                 DEFINED
                                                                                                        (PREFERRED)

                                                                    SOLDER MASK DETAILS
                                                                                                                                         4224561/C 07/2024

            NOTES: (continued)

            3. For more information, see Texas Instruments literature number SLUA271 (www.ti.com/lit/slua271).
            4. Vias are optional depending on application, refer to device data sheet. If any vias are implemented, refer to their locations shown on this view.
               It is recommended that vias under paste be filled, plugged or tented.

                                                                                    www.ti.com

34   提交文档反馈                                                                                                               Copyright © 2024 Texas Instruments Incorporated

## Page 35 (473 chars)

www.ti.com.cn                                                                                         ZHCSAK3O – DECEMBER 2012 – REVISED AUGUST 2024

                                                                                               EXAMPLE STENCIL DESIGN
                 DPY0002A                                                                              X1SON - 0.45 mm max height
                                                                                                                 PLASTIC SMALL OUTLINE - NO LEAD

                                                   2X (0.3)                                                          (0)
                                                                                  SYMM

                                                                                                                      PCB PAD METAL
                                                                                                                      UNDER SOLDER PASTE

                                                                                                                   SYMM
                                                  2X (0.5)
                                                              1                                              2

                                           (R0.05) TYP
                                                                                   (0.7)

                                                                       SOLDER PASTE EXAMPLE
                                                                      BASED ON 0.1 mm THICK STENCIL
                                                                                SCALE:60X

                                                                                                                                  4224561/C 07/2024
                NOTES: (continued)

                5. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate
                  design recommendations.

                                                                                 www.ti.com

Copyright © 2024 Texas Instruments Incorporated                                                                                                 提交文档反馈      35

## Page 36 (2482 chars)

                                                                                                                                                                    PACKAGE OPTION ADDENDUM

       www.ti.com                                                                                                                                                                                                    28-Apr-2026

PACKAGING INFORMATION

       Orderable part number          Status     Material type      Package | Pins     Package qty | Carrier       RoHS             Lead finish/             MSL rating/             Op temp (°C)               Part marking
                                        (1)            (2)                                                            (3)           Ball material            Peak reflow                                              (6)
                                                                                                                                          (4)                      (5)

         TPD1E05U06DPYR               Active      Production       X1SON (DPY) | 2     10000 | LARGE T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125                (BK, C1, C6)
                                                                                                                                                                                                                      C2
        TPD1E05U06DPYR.B              Active      Production       X1SON (DPY) | 2     10000 | LARGE T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125                (BK, C1, C6)
                                                                                                                                                                                                                      C2
         TPD1E05U06DPYT                Last       Production       X1SON (DPY) | 2       250 | SMALL T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125                (BK, C1, C6)
                                     Time Buy                                                                                                                                                                         C2
        TPD1E05U06DPYT.B               Last       Production       X1SON (DPY) | 2       250 | SMALL T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125                (BK, C1, C6)
                                     Time Buy                                                                                                                                                                         C2
       TPD1E05U06DPYTG4               Active      Production       X1SON (DPY) | 2       250 | SMALL T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125                     C1
                                                                                                                                                                                                                      C2
      TPD1E05U06DPYTG4.B              Active      Production       X1SON (DPY) | 2       250 | SMALL T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125                     C1
                                                                                                                                                                                                                      C2
         TPD1E05U06DYAR               Active      Production      SOT-5X3 (DYA) | 2     3000 | LARGE T&R             Yes                  SN             Level-3-260C-168 HR           -40 to 125                    1KS
        TPD1E05U06DYAR.B              Active      Production      SOT-5X3 (DYA) | 2     3000 | LARGE T&R             Yes                  SN             Level-3-260C-168 HR           -40 to 125                    1KS
         TPD4E05U06DQAR               Active      Production       USON (DQA) | 10      3000 | LARGE T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125             (BLG, BRG, DQA)
                                                                                                                                                                                                                    BRY
        TPD4E05U06DQAR.B              Active      Production       USON (DQA) | 10      3000 | LARGE T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125             (BLG, BRG, DQA)
                                                                                                                                                                                                                    BRY
       TPD4E05U06DQARG4               Active      Production       USON (DQA) | 10      3000 | LARGE T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125                    DQA
      TPD4E05U06DQARG4.B              Active      Production       USON (DQA) | 10      3000 | LARGE T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125                    DQA
         TPD6E05U06RVZR               Active      Production       USON (RVZ) | 14      3000 | LARGE T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125                 (BV, BVY)
        TPD6E05U06RVZR.B              Active      Production       USON (RVZ) | 14      3000 | LARGE T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125                 (BV, BVY)
       TPD6E05U06RVZRG4               Active      Production       USON (RVZ) | 14      3000 | LARGE T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125                     BV
      TPD6E05U06RVZRG4.B              Active      Production       USON (RVZ) | 14      3000 | LARGE T&R             Yes               NIPDAU            Level-1-260C-UNLIM            -40 to 125                     BV

(1)
      Status: For more details on status, see our product life cycle.

(2)
   Material type: When designated, preproduction parts are prototypes/experimental devices, and are not yet approved or released for full production. Testing and final process, including without limitation quality assurance,
reliability performance testing, and/or process qualification, may not yet be complete, and this item is subject to further changes or possible discontinuation. If available for ordering, purchases will be subject to an additional
waiver at checkout, and are intended for early internal evaluation purposes only. These items are sold without warranties of any kind.

(3)
      RoHS values: Yes, No, RoHS Exempt. See the TI RoHS Statement for additional information and value definition.

                                                                                                         Addendum-Page 1

## Page 37 (1912 chars)

                                                                                                                                                                      PACKAGE OPTION ADDENDUM

       www.ti.com                                                                                                                                                                                                  28-Apr-2026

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

OTHER QUALIFIED VERSIONS OF TPD1E05U06, TPD4E05U06 :

• Automotive : TPD1E05U06-Q1, TPD4E05U06-Q1

NOTE: Qualified Version Definitions:

           • Automotive - Q100 devices qualified for high-reliability automotive applications targeting zero defects

                                                                                                            Addendum-Page 2

## Page 38 (1111 chars)

                                                                                 PACKAGE MATERIALS INFORMATION

www.ti.com                                                                                                                                            5-Mar-2026

TAPE AND REEL INFORMATION

       REEL DIMENSIONS                                                                        TAPE DIMENSIONS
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

                                                   Q1        Q2          Q1    Q2

                                                   Q3        Q4          Q3    Q4                    User Direction of Feed

                                                              Pocket Quadrants

*All dimensions are nominal
             Device           Package Package Pins                SPQ        Reel   Reel   A0                    B0         K0     P1     W     Pin1
                               Type Drawing                                Diameter Width (mm)                  (mm)       (mm)   (mm)   (mm) Quadrant
                                                                             (mm) W1 (mm)
   TPD1E05U06DPYR             X1SON       DPY           2         10000       180.0           8.4        0.67   1.15       0.46   2.0    8.0     Q2
   TPD1E05U06DPYT             X1SON       DPY           2          250        180.0           9.5        0.66   1.15       0.66   2.0    8.0     Q1
  TPD1E05U06DPYTG4            X1SON       DPY           2          250        180.0           9.5        0.66   1.15       0.66   2.0    8.0     Q1
   TPD1E05U06DYAR             SOT-5X3     DYA           2         3000        178.0           9.5        0.5    1.94       0.73   2.0    8.0     Q1
   TPD4E05U06DQAR              USON       DQA           10        3000        180.0           8.4        1.2     2.7       0.63   4.0    8.0     Q1
   TPD4E05U06DQAR              USON       DQA           10        3000        180.0           9.5        1.18   2.68       0.72   4.0    8.0     Q1
  TPD4E05U06DQARG4             USON       DQA           10        3000        180.0           8.4        1.2     2.7       0.63   4.0    8.0     Q1
   TPD6E05U06RVZR              USON       RVZ           14        3000        178.0        13.5          1.6    3.75       0.7    4.0    12.0    Q1
  TPD6E05U06RVZRG4             USON       RVZ           14        3000        180.0        13.2          1.65    3.8       0.7    4.0    12.0    Q1

                                                                         Pack Materials-Page 1

## Page 39 (569 chars)

                                                                PACKAGE MATERIALS INFORMATION

www.ti.com                                                                                                               5-Mar-2026

 TAPE AND REEL BOX DIMENSIONS

                                                               Width (mm)
                                                                               H

                      W                                   L

*All dimensions are nominal
             Device           Package Type   Package Drawing   Pins         SPQ     Length (mm)   Width (mm)   Height (mm)
    TPD1E05U06DPYR              X1SON             DPY           2           10000      210.0        185.0         35.0
    TPD1E05U06DPYT              X1SON             DPY           2           250        184.0        184.0         19.0
  TPD1E05U06DPYTG4              X1SON             DPY           2           250        184.0        184.0         19.0
    TPD1E05U06DYAR              SOT-5X3           DYA           2           3000       210.0        200.0         42.0
    TPD4E05U06DQAR               USON             DQA           10          3000       210.0        185.0         35.0
    TPD4E05U06DQAR               USON             DQA           10          3000       189.0        185.0         36.0
  TPD4E05U06DQARG4               USON             DQA           10          3000       210.0        185.0         35.0
    TPD6E05U06RVZR               USON             RVZ           14          3000       189.0        185.0         36.0
  TPD6E05U06RVZRG4               USON             RVZ           14          3000       184.0        184.0         19.0

                                                        Pack Materials-Page 2

## Page 40 (205 chars, 4 embedded images)

                                                                GENERIC PACKAGE VIEW
DPY 2                                                              X1SON - 0.45 mm max height
1 x 0.6 mm                                                                PLASTIC SMALL OUTLINE - NO LEAD

             This image is a representation of the package family, actual package may vary.
                           Refer to the product data sheet for package details.

                                                                                                 4231484/A

                                                  www.ti.com

## Page 41 (407 chars, 1 embedded images)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 41.]

                                                                                                                    PACKAGE OUTLINE
DPY0002A                                                         SCALE 11.000
                                                                                                            X1SON - 0.45 mm max height
                                                                                                                    PLASTIC SMALL OUTLINE - NO LEAD

                                                     1.1                                        B
                               A
                                                     0.9

            PIN 1 INDEX AREA
                                                                                                0.7
                                                                                                0.5

                     0.45
                     0.30                                                                              C

                                                                                                            SEATING PLANE
                       0.05
                       0.00                                                                                0.08 C

                                                     0.65

                                   1                                                   2
                                                                                       SYMM
                                                                                                          0.55
                                                                                                       2X
                                                                                                          0.45
                    PIN 1 ID                                                                          0.1    C A B
                  OPTIONAL
                  (45 X 0.1)

                                                    SYMM
                                                                                                0.3
                                                                                           2X
                                                                                                0.2
                                                                                                 0.05       C A B

                                                                                                                                   4224561/C 07/2024

NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing
   per ASME Y14.5M
2. This drawing is subject to change without notice.

                                                                                www.ti.com

## Page 42 (653 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 42.]

                                                                                        EXAMPLE BOARD LAYOUT
 DPY0002A                                                                                      X1SON - 0.45 mm max height
                                                                                                        PLASTIC SMALL OUTLINE - NO LEAD

                                   2X (0.3)                          SYMM

                                              1                                                   2

                                                                                                      SYMM
                                  2X (0.5)

                          (R0.05) TYP
                                                                      (0.7)

                                                       LAND PATTERN EXAMPLE
                                                           EXPOSED METAL SHOWN
                                                                SCALE:60X

                         0.07 MAX                                                                             0.07 MIN
                     ALL AROUND                                                                               ALL AROUND
                                                       METAL EDGE
                                                                                                              METAL UNDER
                                                                               EXPOSED                        SOLDER MASK
                                                                                 METAL
                        EXPOSED
                          METAL                        SOLDER MASK                                            SOLDER MASK
                                                       OPENING                                                OPENING

                                  NON SOLDER MASK                                           SOLDER MASK
                                      DEFINED                                                 DEFINED
                                                                                            (PREFERRED)

                                                        SOLDER MASK DETAILS
                                                                                                                             4224561/C 07/2024

NOTES: (continued)

3. For more information, see Texas Instruments literature number SLUA271 (www.ti.com/lit/slua271).
4. Vias are optional depending on application, refer to device data sheet. If any vias are implemented, refer to their locations shown on this view.
   It is recommended that vias under paste be filled, plugged or tented.

                                                                        www.ti.com

## Page 43 (371 chars)

                                                                               EXAMPLE STENCIL DESIGN
DPY0002A                                                                              X1SON - 0.45 mm max height
                                                                                                 PLASTIC SMALL OUTLINE - NO LEAD

                                   2X (0.3)                                                          (0)
                                                                  SYMM

                                                                                                      PCB PAD METAL
                                                                                                      UNDER SOLDER PASTE

                                                                                                   SYMM
                                  2X (0.5)
                                              1                                              2

                           (R0.05) TYP
                                                                   (0.7)

                                                       SOLDER PASTE EXAMPLE
                                                      BASED ON 0.1 mm THICK STENCIL
                                                                SCALE:60X

                                                                                                                  4224561/C 07/2024
NOTES: (continued)

5. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate
  design recommendations.

                                                                 www.ti.com

## Page 44 (0 chars)

> [Visual/scan page: little or no extractable text. Inspect with `pdf.render_pages` on page 44 (`dpi: 200`, or `region` crop at `dpi: 300`).]

## Page 45 (0 chars)

> [Visual/scan page: little or no extractable text. Inspect with `pdf.render_pages` on page 45 (`dpi: 200`, or `region` crop at `dpi: 300`).]

## Page 46 (587 chars, 1 embedded images)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 46.]

                                                                                                     PACKAGE OUTLINE
 DYA0002A                                                                    SOT (SOD-523) - 0.77 mm max height
                                                                                                             PLASTIC SMALL OUTLINE

                                                   1.7
                                                   1.5
                         A                                PIN 1
                                                          ID AREA

                       0.85
                       0.75                                             2
                                1
                      NOTE 3

                                                   1.3                            0.3         2X 0 -10         0.7
                                B                                            2X                                    TYP
                                                   1.1                            0.1                          0.5

                                                                            2X 8 -10

                 0.77 MAX
                                                                                        C

                                                                                            SEATING PLANE

                      0.15
                 2X                                                                         0.05 C
                      0.08

                                                 SYMM

                         SYMM

                                                                                        0.35
                                                                                  2X
                                                                                        0.25
                                                                                          0.1    C A B
                                                          0.4                             0.05
                                                     2X
                                                          0.2

                                                                                                                     4224978/C 11/2024

NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing
   per ASME Y14.5M.
2. This drawing is subject to change without notice.
3. This dimension does not include mold flash, protrusions, or gate burrs. Mold flash, protrusions, or gate burrs shall not
   exceed 0.15 mm per side.
4. Reference JEITA SC-79 registration except for package height

                                                                    www.ti.com

## Page 47 (462 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 47.]

                                                                                 EXAMPLE BOARD LAYOUT
DYA0002A                                                                    SOT (SOD-523) - 0.77 mm max height
                                                                                                         PLASTIC SMALL OUTLINE

                                                                SYMM
                                         2X (0.67)                                                         (R0.05) TYP

                                  1                                                                  2   SYMM
                      2X (0.4)

                                                                 (1.48)

                                                     LAND PATTERN EXAMPLE
                                                              SCALE:40X

                   0.05 MAX                                               0.05 MIN
                   AROUND                                                 AROUND

                 SOLDER MASK                         METAL                METAL UNDER                    SOLDER MASK
                 OPENING                                                  SOLDER MASK                    OPENING
                                 NON SOLDER MASK                                        SOLDER MASK
                                     DEFINED                                              DEFINED
                                   (PREFERRED)

                                                       SOLDERMASK DETAILS

                                                                                                                4224978/C 11/2024

NOTES: (continued)

5. Publication IPC-7351 may have alternate designs.
6. Solder mask tolerances between and around signal pads can vary based on board fabrication site.

                                                                 www.ti.com

## Page 48 (410 chars)

                                                                               EXAMPLE STENCIL DESIGN
 DYA0002A                                                                 SOT (SOD-523) - 0.77 mm max height
                                                                                                           PLASTIC SMALL OUTLINE

                                       2X (0.67)               SYMM
                                                                                                          (R0.05) TYP

                                 1                                                                  2   SYMM
                      2X (0.4)

                                                                (1.48)

                                                   SOLDER PASTE EXAMPLE
                                                   BASED ON 0.1 mm THICK STENCIL
                                                            SCALE:40X

                                                                                                                   4224978/C 11/2024

NOTES: (continued)

7. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate
   design recommendations.
8. Board assembly site may have different recommendations for stencil design.

                                                                  www.ti.com

## Page 49 (214 chars, 4 embedded images)

                                                                  GENERIC PACKAGE VIEW
DQA 10                                                                 USON - 0.55 mm max height
1 x 2.5, 0.5 mm pitch                                                       PLASTIC SMALL OUTLINE - NO LEAD

               This image is a representation of the package family, actual package may vary.
                             Refer to the product data sheet for package details.

                                                                                                   4230320/A

                                                    www.ti.com

## Page 50 (436 chars, 1 embedded images)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 50.]

                                                                                                               PACKAGE OUTLINE
DQA0010A                                                             SCALE 6.000
                                                                                                           USON - 0.55 mm max height
                                                                                                               PLASTIC SMALL OUTLINE - NO LEAD

                                                   1.1         A
                                 B
                                                   0.9

            PIN 1 INDEX AREA

                                                               2.6
                                                               2.4

                          0.55 MAX                                                  C

                                                                                         SEATING PLANE

                                                                                        0.08 C                                 (0.13) TYP
                                                                                                                  0.05
                                                                                                                  0.00

                                      5
                                                           6

                             4X 0.5

                                                                (R0.125)

                        2X
                         2

                                                                                        0.45
                                                                                   2X
                                                                                        0.35
                                                                                         0.1     C A       B
                                                                                         0.05
                                      1
                                                          10

                                                                                   0.25
                                                                     8X
                         PIN 1 ID                                                  0.15
                      (OPTIONAL)                                                      0.1       C A    B
                                                0.43
                                          10X
                                                0.30                                  0.05       C

                                                                                                                              4220328/A 12/2015
NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing
   per ASME Y14.5M.
2. This drawing is subject to change without notice.

                                                                       www.ti.com

## Page 51 (447 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 51.]

                                                                                   EXAMPLE BOARD LAYOUT
DQA0010A                                                                                   USON - 0.55 mm max height
                                                                                                     PLASTIC SMALL OUTLINE - NO LEAD

                                    10X (0.565)

                                                   1
                                                                                     10

                                    8X (0.2)

                                         SYMM
                                                                                          2X (0.4)

                                        4X (0.5)

                                                                                     6
                                                   5

                                 (R0.05) TYP                      SYMM

                                                                  (0.835)

                                                       LAND PATTERN EXAMPLE
                                                                 SCALE:30X

                                               0.07 MAX                                               0.07 MIN
                                               ALL AROUND                                             ALL AROUND

                      SOLDER MASK                        METAL               METAL UNDER                      SOLDER MASK
                      OPENING                                                SOLDER MASK                      OPENING
                                  NON SOLDER MASK
                                      DEFINED                                                 SOLDER MASK
                                    (PREFERRED)                                                 DEFINED

                                                          SOLDER MASK DETAILS

                                                                                                                    4220328/A 12/2015

NOTES: (continued)

3. For more information, see Texas Instruments literature number SLUA271 (www.ti.com/lit/slua271).

                                                                    www.ti.com

## Page 52 (430 chars)

                                                                               EXAMPLE STENCIL DESIGN
DQA0010A                                                                                USON - 0.55 mm max height
                                                                                                PLASTIC SMALL OUTLINE - NO LEAD

                               10X (0.565)
                                             1
                                                                                          10

                               8X (0.2)

                                                                                                  METAL
                                                                                                  TYP

                                   SYMM
                                                                                               2X (0.36)
                                             3                                            8

                                  4X (0.5)

                                                                                          6
                                             5

                             (R0.05) TYP                         SYMM

                                                                (0.835)

                                                   SOLDER PASTE EXAMPLE
                                                  BASED ON 0.1 mm THICK STENCIL

                                                   EXPOSED PADS 3 & 8:
                                   90% PRINTED SOLDER COVERAGE BY AREA UNDER PACKAGE
                                                        SCALE:40X

                                                                                                                  4220328/A 12/2015
NOTES: (continued)

4. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate
   design recommendations.

                                                                 www.ti.com

## Page 53 (571 chars, 1 embedded images)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 53.]

                                                                                                              PACKAGE OUTLINE
DQA0010B                                                              SCALE 6.000
                                                                                                          USON - 0.55 mm max height
                                                                                                              PLASTIC SMALL OUTLINE - NO LEAD

                                                 1.1            A
                                B
                                                 0.9

                       PIN 1                                    2.6
                 INDEX AREA                                     2.4
                                                                                                                                    0.1 MIN

                                                                                                            0.08 MAX

                                                                                                      OPTIONAL: SIDE WALL PIN DETAIL
                                                                                                                  NOTE 3
                                                                                                                       A-A 40.000

                           0.55 MAX                                                  C

                                                                                          SEATING PLANE

                                                                                         0.08 C                                          (0.1) TYP
                                                SYMM                                                              0.05
                                                                                                                  0.00

                                      5
                                                          6

                           4X 0.5

                      2X                                       SYMM
                             0.35
                       2
                             0.25     3                    8
                                                                                         0.45
                                                                                         0.35
                                                                                           0.1    C A B
                        PIN 1 ID                                                           0.05    C
                                      1
                                                          10

                                                                                    0.25
                                                                      8X
                                                                                    0.15
                                (0.8)
                                                                                      0.1     C A B
                                             0.465                                    0.05     C
                                          8X
                                             0.265
                                                                                                                                        4230307/B 03/2026
NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing
   per ASME Y14.5M.
2. This drawing is subject to change without notice.
3. Minimum 0.1 mm solder wetting on pin side wall. Available for wettable flank version only.

                                                                        www.ti.com

## Page 54 (503 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 54.]

                                                                                   EXAMPLE BOARD LAYOUT
DQA0010B                                                                                   USON - 0.55 mm max height
                                                                                                     PLASTIC SMALL OUTLINE - NO LEAD

                                                                 SYMM

                                   10X (0.565)
                                                   1
                                                                                    10

                                    8X (0.2)

                                         SYMM
                                                                                            (0.3) (0.4)
                                                   3                                 8

                                        ( 0.2)

                                        4X (0.5)

                                                                                     6
                                                   5

                                 (R0.05) TYP
                                                                  (0.8)

                                                                 (0.835)

                                                       LAND PATTERN EXAMPLE
                                                         EXPOSED METAL SHOWN
                                                              SCALE:30X

                                               0.07 MAX                                               0.07 MIN
                                               ALL AROUND                                             ALL AROUND

                      EXPOSED                                                EXPOSED
                        METAL                                                  METAL

                      SOLDER MASK                        METAL             METAL UNDER                        SOLDER MASK
                      OPENING                                              SOLDER MASK                        OPENING
                                  NON SOLDER MASK
                                      DEFINED                                                 SOLDER MASK
                                    (PREFERRED)                                                 DEFINED

                                                           SOLDER MASK DETAILS

                                                                                                                    4230307/B 03/2026

NOTES: (continued)

4. For more information, see Texas Instruments literature number SLUA271 (www.ti.com/lit/slua271).

                                                                   www.ti.com

## Page 55 (381 chars)

                                                                               EXAMPLE STENCIL DESIGN
DQA0010B                                                                                USON - 0.55 mm max height
                                                                                                 PLASTIC SMALL OUTLINE - NO LEAD

                                                                 SYMM

                                10X (0.565)

                                              1                                            10

                              8X (0.2)

                                                                                                2X (0.6)

                                    SYMM
                                                                                                 2X (0.3)   2X (0.4)
                                              3                                            8

                                   4X (0.5)

                                                                                           6
                                              5

                              (R0.05) TYP
                                                                   0.8
                                                                 (0.835)

                                                    SOLDER PASTE EXAMPLE
                                                   BASED ON 0.1 mm THICK STENCIL
                                                             SCALE:40X

                                                                                                                       4230307/B 03/2026
NOTES: (continued)

5. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate
   design recommendations.

                                                                 www.ti.com

## Page 56 (622 chars)

                              重要通知和免责声明
TI“按原样”提供技术和可靠性数据（包括数据表）、设计资源（包括参考设计）、应用或其他设计建议、网络工具、安全信息和其他资源，不
保证没有瑕疵且不做出任何明示或暗示的担保，包括但不限于对适销性、与某特定用途的适用性或不侵犯任何第三方知识产权的暗示担保。
这些资源可供使用 TI 产品进行设计的熟练开发人员使用。您将自行承担以下全部责任：(1) 针对您的应用选择合适的 TI 产品，(2) 设计、验
证并测试您的应用，(3) 确保您的应用满足相应标准以及任何其他安全、安保法规或其他要求。
这些资源如有变更，恕不另行通知。TI 授权您仅可将这些资源用于研发本资源所述的 TI 产品的相关应用。严禁以其他方式对这些资源进行复
制或展示。您无权使用任何其他 TI 知识产权或任何第三方知识产权。对于因您对这些资源的使用而对 TI 及其代表造成的任何索赔、损害、
成本、损失和债务，您将全额赔偿，TI 对此概不负责。
TI 提供的产品受 TI 销售条款)、TI 通用质量指南 或 ti.com 上其他适用条款或 TI 产品随附的其他适用条款的约束。TI 提供这些资源并不会扩
展或以其他方式更改 TI 针对 TI 产品发布的适用的担保或担保免责声明。 除非德州仪器 (TI) 明确将某产品指定为定制产品或客户特定产品，
否则其产品均为按确定价格收入目录的标准通用器件。
TI 反对并拒绝您可能提出的任何其他或不同的条款。
IMPORTANT NOTICE

                            版权所有 © 2026，德州仪器 (TI) 公司
                              最后更新日期：2025 年 10 月
