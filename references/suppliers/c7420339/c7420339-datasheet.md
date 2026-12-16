---
source_pdf: "c7420339-datasheet.pdf"
sha256: "a6da12f00e3463dc84a23ae145d643f3e4b8ca2d3efe78ddbd8c52529e9366c2"
supplier_code: "C7420339"
part_number: "BSS138"
manufacturer: "R+O(宏嘉诚)"
language: mixed
pages: 4
text_pages: 4
scanned: false
parser: poppler-layout@1.1
---

# c7420339-datasheet.pdf

> Language: `mixed` · Pages: 4 (4 with text). Read pin tables and specifications directly from this Markdown; inspect schematics, curves, and mechanical package drawings with `pdf.render_pages` (use `region` for 300 DPI crop zoom).

## Document Outline

- p.1 · L23 — Features
- p.1 · L23 — Ordering Information

## Page 1 (947 chars, 2 embedded images)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 1.]

                                    SOT-23 Plastic-Encapsulate MOSFETS
   Features
•VDSS=50V
                                                                                                          Drain-source Voltage
•ID=340mA
•RDS(on)@VGS=10V ＜ 2.5Ω
                                                                                                                  50 V
•RDS(on)@VGS=4.5V ＜ 3.0Ω                                                                                     Drain Current
•Trench Power LV MOSFET technology                                                                            0.34 Ampere
•High density cell design for low RDS(ON)
•High Speed switching

   Applications                                                                                                      SOT-23
•Battery protection
•Load switch
•Power management

   Mechanical Data
•Case: SOT-23
 Molding compound meets UL 94V-0 flammability rating, RoHS-
 compliant,halogen-free
•Terminals: Solder plated, solderable per MIL-STD-750,Method 2026

   Function Diagram
                                                                                         D
                                                         D
                                                         3

                                                       SS
                                                                                     G
                                                  1           2
                                                  G           S                          S

   Maximum Ratings (Ta=25℃ Unless otherwise specified)

                           PARAMETER                                        SYMBOL                   UNIT                 VALUE

                       Drain-source Voltage                                   VDS                     V                     50

                       Gate-source Voltage                                    VGS                     V                    ±20

                                          TA=25℃ @ Steady State                                                            340
               Drain Current                                                  ID                     mA
                                          TA=70℃ @ Steady State                                                            272

                       Pulsed Drain Current                                   IDM                     A                     2.5

                     Total Power Dissipation                                  PD                     mW                    350

                      Junction temperature                                    TJ                      ℃                  -55 ~+150

                       Storage temperature                                    Tstg                    ℃                  -55 ~+150

    Thermal Resistance Junction-to-Ambient @ Steady State                    RθJA                    ℃/W                   357

   Ordering Information

     PACKAGE           PACKAGE CODE          UNIT WEIGHT(g)       REEL(pcs)              BOX(pcs)         CARTON(pcs)   DELIVERY MODE

      SOT-23                   R1                0.008               3000                    45000          180000               7''

## Page 2 (1130 chars)

 Static Parameter Characteristics (Ta=25℃ Unless otherwise specified)

                 PARAMETER                 SYMBOL            Condition             UNIT   Min   Typ         Max

        Drain-Source Breakdown Voltage      BVDSS         VGS= 0V, ID=250μA          V    50     －           －

        Zero Gate Voltage Drain Current      IDSS          VDS=50V, VGS=0V          μA    －      －           0.5

                                             IGSS1       VGS= ±20V, VDS=0V           nA   －      －          ±100
          Gate-Body Leakage Current
                                             IGSS2       VGS= ±10V, VDS=0V           nA   －      －          ±50

           Gate Threshold Voltage (1)       VGS(th)       VDS= VGS, ID=250μA         V    0.8    1.2         1.6

                                                         VGS= 10V, ID=300mA               －      1.1         2.5
   Static Drain-Source On-Resistance (1)    RDS(ON)                                  Ω
                                                         VGS= 4.5V, ID=200mA              －      1.2         3.0

            Diode Forward Voltage            VSD          IS=300mA, VGS=0V           V    －      －           1.2

Maximum Body-Diode Continuous Current         IS                 －                   A    －      －           0.34

 Dynamic Parameters (Ta=25℃ Unless otherwise specified)

                 PARAMETER                 SYMBOL            Condition             UNIT   Min   Typ         Max

               Input Capacitance             Ciss                                         －      60          －
                                                               VDS=25V
              Output Capacitance             Coss               VGS=0V               pF   －      15          －
                                                               f=1MHZ
         Reverse Transfer Capacitance        Crss                                         －      6.5         －

 Switching Parameters (Ta=25℃ Unless otherwise specified)

                 PARAMETER                 SYMBOL            Condition             UNIT   Min   Typ         Max

               Total Gate Charge              Qg                                          －      1.7         －
                                                               VGS=10V
              Gate-Source Charge             Qgs               VDS=25V              nC    －      0.4         －
                                                               ID=0.3A
              Gate-Drain Charge              Qgd                                          －     0.224        －

           Reverse Recovery Charge           Qrr                                    nC    －     2.65         －
                                                       IF=0.3A, di/dt=100A/us
            Reverse Recovery Time             t rr                                   nS   －     12.2         －

            Turn-on Delay Time (1)(2)       tD(on)                                        －      2.6         －

            Turn-on Rise Time (1)(2)          tr                                          －     18.8         －
                                                          VDD=25V, VGS=10V,
                                                                                     nS
                                                          ID=0.3A, RGEN=6Ω
            Turn-off Delay Time (1)(2)      tD(off)                                       －      9.7         －

             Turn-off fall Time (1)(2)        tf                                          －      47          －

## Page 3 (405 chars)

Ratings And Characteristics Curves (Ta=25℃ Unless otherwise specified)

                                   睠睟睟7
                                                   睤睟7
                                                    督睟7                                                                 睠睟V4
                                                                                    3 %4 0/
                                                                                    MJNJUFE                              睠睟睟V4
                                                   睢睟7
                                                                                                                         睠NT
                                                                                                                         睠睟NT
                                                                                                                         睠睟睟NT
                                                   7睡睟7
                                                    (4
                                                                                                         %$              睠T
                                                                                    5睠睤睟ǳ
                                                                                    + .BY
                                                                                    5睡睤ǳ
                                                                                     "
                                                                                    4JOHMF1VMTF

                                      70-5"(& 7                                                                70-5"(& 7

                Fig.1 Output Characteristics                                                   Fig.2 Safe Operation Area

                                                                       70-5"(& 7

                                                                                               7睡睤7
                                                                                                %4

              $JTT
                                    $PTT

       $STT

                                      70-5"(& 7

          Fig.3 Capacitance Characteristics                                                          Fig.4 Gate Charge

                        7督睤7
                         (4

                                                                                                                   7睠睟7
                                                                                                                    (4

                                    7睠睟7
                                     (4

              Fig.5 Drain-Source on Resistance                                              Fig.6 Drain-Source on Resistance

## Page 4 (479 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 4.]

Package Outline Dimensions (SOT-23)

                                                                                                       Dimensions
                 D                                 θ
                 b
                                                                  Symbol                 Millimeters                     Inches
                                                   0.25
                                           L1                                   Min.              Max.         Min.               Max.
                                                                     A           0.90                1.15      0.035              0.045
                                                                     A1              -               0.10           -             0.004
        E1                         E                                 A2          0.90                1.05      0.035              0.041
                                                                     b           0.30                0.50      0.012              0.020
                                               L                     c           0.10                0.20      0.004              0.008
             e                             c
                                                                     D           2.80                3.00      0.110              0.118
                 e1                                                  E           1.20                1.40      0.047              0.055
                                                                     E1          2.25                2.55      0.089              0.100
                                                                     e                    0.950TYP                       0.037TYP
                              A2   A                                 e1          1.80                2.00      0.071              0.079
                                                                     L                    0.550REF                       0.022REF
                                                                     L1          0.30                0.50      0.012              0.020
                              A1
                                                                     θ               -                8°            -               8°

Suggested Pad Layout

                          J
                                                                                                       Dimensions

                                                                  Symbol                 Millimeters                     Inches
                      K
                                                                                Min.              Max.         Min.               Max.
                                       M
                                                                     J           0.75                0.85      0.030              0.033

                                                                     K           0.85                0.95      0.033              0.037

                                                                     M           1.95                2.05      0.077              0.081
                          N
                                                                     N           1.85                1.95      0.073              0.077
