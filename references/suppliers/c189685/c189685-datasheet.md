---
source_pdf: "c189685-datasheet.pdf"
sha256: "a72d7770e876ecbf11fef8c7b9486cf78a065c3c6785e2ab3b96e7f3e6b1f1e7"
supplier_code: "C189685"
part_number: "CESD12VD5"
manufacturer: "CJ(江苏长电/长晶)"
language: en
pages: 6
text_pages: 5
scanned: false
parser: poppler-layout@1.1
---

# c189685-datasheet.pdf

> Language: `en` · Pages: 6 (5 with text). Read pin tables and specifications directly from this Markdown; inspect schematics, curves, and mechanical package drawings with `pdf.render_pages` (use `region` for 300 DPI crop zoom).

## Document Outline

- p.1 · L24 — FEATURES
- p.1 · L24 — APPLICATIONS
- p.4 · L156 — TYPICAL CHARACTERISTICS

## Page 1 (1149 chars)

> [Formula glyph warning: custom math symbols may be mangled in plain text; verify equations visually with `pdf.render_pages` on page 1.]

                    JIANGSU CHANGJIANG ELECTRONICS TECHNOLOGY CO., LTD

                         SOD-523 Plastic-Encapsulate Diodes
CESD12VD5                 Uni-direction ESD Protection Diode

DESCRIPTION                                                                                    SOD-523
    Designed to protect voltage sensitive electronic components from ESD and other

transients. Excellent clamping capability, low leakage, and fast response time provide

best in class protection on designs that are exposed to ESD.

    The combination of small size, high level of ESD protection makes them a flexible

solution for applications such as Digital cameras,cellular phones, and MP3 Players. It

is designed to replace multiplayer varistors (MLV) in consumer equipments

applications such as mobile phone, notebook, PAD, STB, LCD TV etc.

FEATURES
     Uni-directional ESD protection of one line                        Fast response time

     Reverse stand−off voltage: 12V                                    JESD22-A114-B ESD Rating of class 3B per human

     Low reverse clamping voltage                                       body model

     Low leakage current                                               IEC 61000-4-2 Level 4 ESD protection
     Excellent package:1.20mm×0.80mm×0.60mm

APPLICATIONS
     Computers and peripherals                                        Portable electronics

     Digital Cameras                                                  Mp3 Players

     Audio and video equipment                                        Other electronics equipments communi-

     Cellular handsets and accessories                                 cation systems

 MARKING
                                                        ZM = Device code

                                                        Solid dot = Green molding compound device,if none,

                                                                       the normal device

                                                        The marking bar indicates the cathode

       Front side

## Page 2 (833 chars)

MAXIMUM RATINGS ( Ta=25℃ unless otherwise noted )

                                      Parameter                                     Symbol           Limit         Unit
IEC 61000-4-2 ESD Voltage                                               Air Model                     ±25
                                                                    Contact Model                     ±25
                                                                                     VESD(1)                        kV
JESD22-A114-B ESD Voltage                                    Per Human Body Model                     ±16
ESD Voltage                                                        Machine Model                      ±0.4
                                                                                            (2)
Peak Pulse Power                                                                      PPP             220           W
                                                                                            (2)
Peak Pulse Current                                                                    IPP              9            A
Lead Solder Temperature − Maximum (10 Second Duration)                                 TL             260           ℃

Junction Temperature                                                                   Tj             150           ℃

Storage Temperature Range                                                              Tstg        -55 ~ +150       ℃

 (1).Device stressed with ten non-repetitive ESD pulses.

 (2).Non-repetitive current pulse 8/20µs exponential decay waveform according to IEC61000-4-5.

ESD standards compliance
IEC61000-4-2 Standard                                                   JESD22-A114-B Standard

       Contact Discharge                Air Discharge                  ESD Class        Human Body Discharge V

 Level      Test Voltage kV     Level      Test Voltage kV                  0                       0～249

   1               2              1               2                       1A                       250～499
                                                                          1B                       500～999
   2               4              2               4                       1C                      1000～1999

   3               6              3               8                        2                       2000～3999
                                                                          3A                       4000～7999
   4               8              4               15                      3B                      8000～15999

    ESD pulse waveform according to IEC61000-4-2              8/20μs pulse waveform according to IEC 61000-4-5

www.cj-elec.com                                              2                                              D, Feb,2014

## Page 3 (653 chars)

ELECTRICAL PARAMETER

  Symbol                            Parameter
     VC       Clamping Voltage @ IPP
     IPP      Peak Pulse Current
    VBR       Breakdown Voltage @ IT
     IT       Test Current
     IR       Reverse Leakage Current @ VRWM
   VRWM       Reverse Standoff Voltage
     VF       Forward Voltage@ IF
     IF       Forward Current
                                                                            V-I characteristics for a uni-directional TVS

ELECTRICAL CHARACTERISTICS(Ta=25℃ unless otherwise specified)

           Parameter             Symbol                   Test conditions        Min      Typ      Max         Unit
                                         （1 ）
 Reverse stand off voltage       VRWM                                                               12          V

 Reverse leakage current            IR          VRWM=12V                                            1           μA

 Breakdown voltage                 V(BR)        IT=1mA                           14.1              16.5         V
                                     （2）
 Clamping voltage                  VC           IPP=9 A                                             24          V

 Forward voltage                    VF          IF=10mA                                            0.9          V

 Junction capacitance               CJ          VR=0V,f=1MHz                               45                   pF

(1).Other voltages available upon request.

(2).Non-repetitive current pulse 8/20μs exponential decay waveform according to IEC61000-4-5

## Page 4 (447 chars)

TYPICAL CHARACTERISTICS

                                                      Forward Characteristics                                                                                           Reverse Characteristics
                         100                                                                                                                 100
                                    Pulsed                                                                                                             Pulsed

                                                                                                                                             80

    (mA)                                                                                                                (mA)
                          10
                                                                                                                                                                                           Ta=100℃
    IF

                                                                                                                        REVERSE CURRENT IR
                                                                                                                                             60
                                                             =1

    FORWARD CURRENT
                                                               00
                           1                                     ℃
                                                            T   a      T=
                                                                       a 25                                                                                              Ta=25℃
                                                                           ℃                                                                 40

                          0.1
                                                                                                                                             20

                         0.01                                                                                                                 0
                            200         300         400     500      600       700      800       900   1000                                       0            5         10       15           20              25        30

                                                    FORWARD VOLTAGE            VF    (mV)                                                                                REVERSE VOLTAGE    VR        (V)

                                                          Power Derating Curve                                                                                      Capacitance Characteristics
                          30                                                                                                                 60
                                    Ta=25℃                                                                                                                                                                       Ta=25℃
                                    tp=8/20us                                                                                                                                                                    f=1MHz

                                                                                                                                             50
                          25

CLAMPING VOLTAGE VC(V)
                                                                                                               JUNCTION CAPACITANCE          40

                          20

                                                                                                                      CJ (pF)                30

                          15
                                                                                                                                             20

                          10                                                                                                                 10
                                0               2               4              6              8          10                                        0                3              6                        9             12

                                                REVERSE PEAK PULSE CURRENT IPP(A)                                                                                       REVERSE VOLTAGE    VR        (V)

## Page 5 (362 chars)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 5.]

PACKAGE OUTLINE AND PAD LAYOUT INFORMATION

62'3DFNDJH2XWOLQH'LPHQVLRQV

                                        'LPHQVLRQV,Q0LOOLPHWHUV   'LPHQVLRQV,Q,QFKHV
                               6\PERO
                                          0LQ              0D[       0LQ             0D[
                                A        0.510            0.770     0.020           0.031
                                A1       0.500            0.700     0.020           0.028
                                 b       0.250            0.350     0.010           0.014
                                 c       0.080            0.150     0.003           0.006
                                D        0.750            0.850     0.030           0.033
                                E        1.100            1.300     0.043           0.051
                                E1       1.500            1.700     0.059           0.067
                                E2             0.200 REF                  0.008 REF
                                 L       0.010            0.070     0.001           0.003
                                                7° REF                     7° REF

62'6XJJHVWHG3DG/D\RXW

## Page 6 (22 chars)

> [Visual/scan page: little or no extractable text. Inspect with `pdf.render_pages` on page 6 (`dpi: 200`, or `region` crop at `dpi: 300`).]
