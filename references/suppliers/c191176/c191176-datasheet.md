---
source_pdf: "c191176-datasheet.pdf"
sha256: "fc20ac3b8e5de0e749a55563bfef8f0e72a1fb944cc1f3fd8391504f619414bc"
supplier_code: "C191176"
part_number: "IP5310"
manufacturer: "INJOINIC(英集芯)"
language: zh
pages: 22
text_pages: 18
scanned: false
parser: poppler-layout@1.1
---

# c191176-datasheet.pdf

> Language: `zh` · Pages: 22 (18 with text). Read pin tables and specifications directly from this Markdown; inspect schematics, curves, and mechanical package drawings with `pdf.render_pages` (use `region` for 300 DPI crop zoom).

## Document Outline

- p.1 · L48 — 1 特性
- p.1 · L48 — 2 应用
- p.1 · L48 — 3 简介
- p.2 · L90 — 4 引脚定义
- p.4 · L180 — 5 内部框图
- p.5 · L213 — 6 IP系列移动电源IC型号选择表
- p.6 · L258 — 7 极限参数
- p.6 · L258 — 8 推荐工作条件
- p.6 · L258 — 9 电气特性
- p.8 · L367 — 10 功能描述
  - p.8 · L367 — 升压
  - p.8 · L367 — 充电
  - p.9 · L390 — 状态转换图
  - p.9 · L390 — TYPE-C
  - p.12 · L430 — 按键
  - p.14 · L462 — 灯显模式
  - p.16 · L516 — 电池内阻设定
  - p.16 · L516 — 手机插入自动检测
  - p.16 · L516 — 手机充电电流智能识别
  - p.16 · L516 — 电池类型选择
  - p.17 · L550 — 电池平台选择
  - p.17 · L550 — NTC功能
  - p.17 · L550 — LIGHT照明
  - p.18 · L594 — I2C
- p.19 · L641 — 10 典型应用原理图
- p.21 · L798 — 11封装信息
- p.22 · L802 — 责任及版权申明

## Page 1 (855 chars, 2 embedded images)

> [Formula glyph warning: custom math symbols may be mangled in plain text; verify equations visually with `pdf.render_pages` on page 1.]

    3A 充电 3.1A 放电集成 TYPE_C 协议移动电源 SOC
1 特性                                     2 应用
    同步开关充放电                                移动电源/充电宝
      3.1A 同步升压转换,3A 同步开关充电                手机、平板电脑等便携式设备
      升压效率高达 93%
      充电效率高达 92%                        3 简介
      内置电源路径管理，支持边充边放
    充电                                      IP5310 是一款集成升压转换器、锂电池充电管
      自动调节充电电流，匹配适配器输出能力                理、电池电量指示和 TYPE_C 协议的多功能电源管
      支持 TYPEC 口 3A、MICRO B 口 2A 充电
                                         理 SOC，为移动电源提供完整的电源解决方案。
      输入 BC1.2 充电检测,兼容主机 USB 充电
                                             IP5310 的高集成度与丰富功能，使其在应用时
      支持 4.20V、4.30V、4.35V 和 4.4V 电池
      支持电池温度 NTC 保护                     仅需极少的外围器件，并有效减小整体方案的尺寸，
    电量显示                                降低 BOM 成本。
      支持 4 / 3/ 2/1 颗 LED 电量显示              IP5310 只需一个电感实现降压与升压功能。
      电池电量曲线可 PIN 选，显示灯更均匀              DC-DC 转换器工作在 500KHz，可以支持低成本电
    功能丰富                                感和电容。
      自动检测手机插入和拔出
                                             IP5310 的同步升压系统提供全程 3.1A 输出电
      集成 TYPE-C DRP 协议，支持单口输入输出
                                         流，转换效率高至 92%。空载时，自动进入休眠状
      支持负载大电流线补功能
      集成双路手机充电电流智能识别 DCP                态。
    低功耗                                     IP5310 采用开关充电技术，提供高达 3A 电流，
      智能识别负载，自动进待机                      充电效率高至 90%。内置 IC 温度和输入电压智能
    BOM 极简                              调节充电电流。
      功率 MOS 内置，单电感实现充放电                    IP5310 支持 I2C 接口读取芯片信息（定制型号
    多重保护、高可靠性                           IP5310_I2C），可定制电池电量曲线，可精准显示
      输出过流、过压、短路保护
                                         电池电量。支持 1/2/3/4 颗 LED 电量显示和照明功
      输入过压、过充、过放、过流放电保护
      整机过温保护，电池温度 NTC 保护                能。
      ESD 4KV，瞬间耐压 11V                      IP5310 采用 QFN32 5*5mm 封装
    深度定制
      I2C 接口，可灵活、低成本定制方案

## Page 2 (362 chars, 2 embedded images)

                                              AGND                            GND          KEY
                                                                              EPAD
                  VIN                                                                      LIGHT                  BAT
                                      VIN
        Micro-B                      DMB                                                   RSET
                  GND                DPB
                                                                                           VSET                    BAT

                                 VBUS
                  VBUS
                                 CC1
                   CC1
        TYPE-C     CC2           CC2
                  GND
                                 VBUSG
                                     DMC

                                     DPC
                                                     IP5310
                                                                                            L3

                  VOUT
                                     VOUT                                                   L1
                  DM
        TYPE-A    DP                 DMA
                                                                                            L2
                  GND                DPA

                                                                                                                 BAT
                                                                                       VTHS

                                                                                           NTC
                                            LX LX LX LX LX                           BAT

                                                                        1UH

                                图 1 简化应用原理图(4 LED 指示电量)

4 引脚定义
                                      L1    LIGHT   DPB     DMB   DPA   DMA   DPC    DMC

                                      32 31 30 29 28 27 26 25
                           L2    1                           24                                    VIN
                           L3    2                                                     23          VIN
                         VSET    3                                                     22          VOUT
                         VTHS    4                          IP5310                     21          VOUT
                         RSET    5                          QFN32                      20          VOUT
                          NTC    6                                                     19          VOUT
                         AGND    7                                                     18           LX
                          KEY    8                           17                                     LX
                                       9 10 11 12 13 14 15 16

                                             VBUS
                                                    VBUSG
                                      BAT                   CC1   CC2   LX    LX     LX

                                               图 2                IP5310 引脚图

## Page 3 (423 chars, 2 embedded images)

引脚序号    引脚名称                      描述
 1        L2    电量灯驱动引脚 L2，I2C 功能时为 SDA
 2        L3    电量灯驱动引脚 L3，I2C 功能时为 MCU 唤醒引脚
 3       VSET   电池类型设置， 4.20V/4.35V/4.40V
 4      VTHS    电池平台选择
 5       RSET   电池内阻补偿，可微调电量曲线
 6       NTC    温敏电阻检测引脚
 7      AGND    模拟地
 8       KEY    按键输入引脚
 9       BAT    电芯供电脚
 10     VBUS    VBUS 充电电源检测引脚
 11     VBUSG   VBUS 充电输入 PMOS 控制引脚
 12      CC1    TYPE-C 检测引脚 CC1
 13      CC2    TYPE-C 检测引脚 CC2
14~18     LX    DCDC 开关节点，连接电感
19~22   VOUT    5V 输出引脚
23~24    VIN    5V 输入引脚
 25      DMC    输出 DCP D1-
 26      DPC    输出 DCP D1+
 27     DMA     输出 DCP D0-
 28      DPA    输出 DCP D0+
 29      DMB    NC 悬空
 30      DPB    NC 悬空
 32     LIGHT   照明灯驱动引脚，开漏输出
 32       L1    电量灯驱动引脚 L1，I2C 功能时为 SCK

 33     EPAD    功率地和散热地，需要保持与 GND 良好接触

## Page 4 (192 chars, 2 embedded images)

5 内部框图
                                                            L=1uH
              TypeC

          VBUSG          VBUS         LX                          BAT

                                                                                                     VBAT+
   VIN

MicroB
                   PMOS1
                                                        Bandgap

  VOUT
                                                                                    OP(TH)
          PMOS2
                                                       SYSTEM
                                                      CONTROL                       VTHS      VTHS
         Boost/Charger
            driver
                                                                                              RSET
                                                                              RSET&VSET
                                                      I2C                                     VSET
 LIGHT
                                Key              LED driver                DCP/CC

                                KEY              L3     L2 L1           DP DM CC1 CC2
                                                      /SDA /SCL

                                           图 3       IP5310 内部框图

## Page 5 (590 chars, 2 embedded images)

6 IP 系列移动电源 IC 型号选择表
             充放电                                       主要特点                                 封装
IC 型号                       LED
          放电        充电               照明灯       按键       I2C   DCP   Type-C   QC 认证     规格        兼容
                           灯数
IP5303    1.0A      1.2A    1,2       √            √    -      -      -         -       eSOP8

                                      √            √    -      -      -         -                  PIN2PIN
IP5305    1.0A      1.2A   1,2,3,4                                                      eSOP8

IP5306    2.4A      2.1A   1,2,3,4    √            √    -      -      -         -       eSOP8

IP5206    2A(Max)   1.5A   3,4,5      √            √    -      -      -         -      eSOP16

                                      √            √    -      -      -         -                  PIN2PIN
IP5108E    2.0A     1.0A   3,4,5                                                       eSOP16

IP5108    2.0A      2.0A   3,4,5      √            √    √      -      -         -      eSOP16

IP5207    1.2A      1.2A   3,4,5      √            √    -      -      -         -      QFN24

                                      √            √    -     √                 -
                                                                                                   PIN2PIN
IP5207T   1.2A      1.2A   1,2,3,4                                                     QFN24

IP5109    2.1A      2.1A   3,4,5      √            √    √      -      -         -      QFN24

IP5209    2.4A      2.1A   3,4,5      √            √    √     √                 -      QFN24

IP5189T   2.1A      2.1A   1,2,3,4    √            √    -     √       -         -      QFN24

IP5219    2.4A      2.1A   1,2,3,4    √            √    √     √      √          -      QFN24

IP5310    3.1A      3.1A   1,2,3,4    √            √    √     √      √          -      QFN32

IP5312     15W      4A     2,3,4,5    √            √    √     √       -         -      QFN32

                                      √            √    √     √       -        √
                                                                                                   PIN2PIN
IP5318Q    18W      4.8A   2,3,4,5                                                     QFN40

IP5318     18W      4.8A   2,3,4,5    √            √    √     √      √         √       QFN40

## Page 6 (604 chars, 2 embedded images)

7 极限参数
              参数                            符号                         值                        单位
        端口输入电压范围                                VIN                 -0.3 ~ 6.0                   V
             结温范围                               TJ                  -40 ~ 150                    ℃
         存储温度范围                             Tstg                    -60 ~ 150                    ℃
        热阻（结温到环境）                               θJA                    40                       ℃/W
        人体模型（HBM）                           ESD                         4                        KV

*高于绝对最大额定值部分所列数值的应力有可能对器件造成永久性的损害，在任何绝对最大额定值条件下
暴露的时间过长都有可能影响器件的可靠性和使用寿命

8 推荐工作条件
         参数                   符号                 最小值         典型值                 最大值            单位

        输入电压                  VIN                     4.65     5                 5.5             V

        负载电流                   I                       0      3.1                 4              A

*超出这些工作条件，器件工作特性不能保证。

9 电气特性
除特别说明，TA=25℃，L=1uH
                                                                       最小         典型      最大
        参数           符号                           测试条件                                                单位
                                                                        值          值       值
充电系统

输入电压                  VIN      VBAT=3.7V                                4.65          5   5.5         V

输入过压                VINOV                                               5.51      5.6     5.8         V

输入欠压保护              VINUV                                               4.3       4.4     4.65        V

                    CV4.2V     VSET PIN 悬空                              4.21      4.24    4.27        V

CV 恒压充电电压           CV4.35V    VSET PIN 接地                              4.36      4.38    4.42        V

                    CV4.4V     VSET PIN 接 VBAT                          4.41      4.43    4.46        V

充电截止电流               Istop     输入 5V                                    200       300     500         mA

                     IVIN      VIN 口充电电流输入端电流, VBAT=3.7V                1.8           2   2.2         A
充电电流
                     Ivbus     VBUS 口充电时电池端电流, VBAT=3.7V                2.3       2.8     3.2         A

涓流充电电流               ITRKL     VIN=5v，BAT=2.7v                           50       150     300         mA

涓流截止电压              VTRKL                                               2.9           3   3.1         V

## Page 7 (708 chars, 2 embedded images)

再充电阈值           VRCH                                         4.08     4.1     4.13     V

充电截止时间           TEND                                         20      24       27     Hour

升压系统

电池工作电压           VBAT                                        2.9              4.4      V

低电关机电压         VBATLOW      IOUT=2A                          2.85    2.95     3.1      V
开关工作电池输入
                 IBAT       VBAT=3.7V，VOUT=5.1V，fs=500KHz     2        5       20     mA
电流
                            VBAT=3.7V @0A                    5.0     5.12     5.25     V
DC 输出电压         VOUT
                            VBAT=3.7V @3.1A                  4.75      5      5.25     V

输出电压纹波          ΔVOUT       VBAT=3.7V，VOUT=5.0V，fs=375KHz     50      100     150     mV

升压系统供电电流         Ivout                                        0       3.1              A
升压系统过流关断
                                                             3.3      3.8     4.2      A
电流
负载过流检测时间         TUVD       输出电压持续低于 4.2V                     10      30       50     ms

负载短路检测时间        TOCD        输出电流持续大于 5A                      100      150     200      us

控制系统

                            放电开关频率                           300      375     450     KHz
开关频率              fs
                            充电开关频率                           450      500     550     KHz

PMOS 导通电阻                                                     15      20       25     mΩ

NMOS 导通电阻       rDSON                                         10      15       20     mΩ
VIN 和 VOUT
                            VIN=5V                            60      75       90     mΩ
PMOS 导通电阻
电池输入待机电流         ISTB       VIN=0V，VBAT=3.7V                  50      100     150     uA

LED 照明驱动电流      Ilight                                        20      30       40     mA
                  IL1
LED 显示驱动电流        IL2                                         2       10       20     mA
                  IL3
负载自动检测时间        TloadD      负载电流持续小于 45mA                     25      32       44      s

轻载关机电流           Iplout     VBAT=3.7V                         20      45       80     mA

短按键唤醒时间       TOnDebounce                                     50      60      300     ms

打开 light 时间    TKeylight                                     1.2       2       3       s

热关断结温            TOTP       上升温度                             110      125     140      ℃

热关断接触迟滞         ΔTOTP                                         30      40       50      ℃

## Page 8 (451 chars, 3 embedded images)

10 功能描述

升压

  IP5310 集成一个输出 5V，负载能力 3.1A 的升压 DCDC 转换器。开关频率 375KHz，3.7V
输入，5V/2.1A 时效率为 95%；3.7V 输入，5V/3.1A 效率为 92.5%。 内置软启动功能，防止在
启动时的冲击电流过大引起故障，集成输出过流，短路，过压，过温等保护功能，确保系统稳定
可靠的工作。升压系统输出电流可随温度自动调节，确保 IC 温度在设定温度以下。
  IP5310 效率曲线如下图

                       图 4    IP5310 升压效率图

充电

  IP5310 拥有一个同步开关结构的恒流、恒压锂电池充电器。当电池电压小于3V时，采用100mA涓流
充电；当电池电压大于3V，进入恒流充电；当电池电压大于4.2V/4.35V/4.4V， 进入恒压充电。充电完成
后，若电池电压低于4.1V后，重新开启电池充电。
  IP5310 支持 TYPEC 口最大电池端 3A 充电，MIRCO 口 2A 充电，IP5310 充电会自动调节充电电流
大小，来适应不同负载能力的适配器，确保不拉挂适配器。
  IP5310 支持输入 BC1.2 充电检测,兼容主机 USB 充电；

## Page 9 (246 chars, 2 embedded images)

状态转换图

                                                          工作状态

     充电器插入|长按Key|短按KEY|负载
         设备连接到输出

                                                                     OR 无充电设备&输出轻载32S
                                                           VABT<3V
                                                                     OR 无充电设备&KEY双击按
                                                                           键关机

                                    待机状态

TYPE-C

放电属性。带有 Try.SRC 功能，当连接到对方为 DRP 设备时，可优先给对方充电。
  当作为 DFP 工作时，对外输出可以设置 Default、1.5A、3A 三种电流能力信息（三选 1，默认 3A）；
当作为 UFP 工作时，可识别出对方的输出电流能力。
                                                   VREG

                                           Rp_DF      Rp_1P5         Rp_3P0
                            VREF1

                            VREF2                                         CC1/CC2

                                                          Rd

                            VREF3

## Page 10 (76 chars, 5 embedded images)

> [Visual/scan page: little or no extractable text. Inspect with `pdf.render_pages` on page 10 (`dpi: 200`, or `region` crop at `dpi: 300`).]

## Page 11 (22 chars, 5 embedded images)

> [Visual/scan page: little or no extractable text. Inspect with `pdf.render_pages` on page 11 (`dpi: 200`, or `region` crop at `dpi: 300`).]

## Page 12 (163 chars, 3 embedded images)

> [Formula glyph warning: custom math symbols may be mangled in plain text; verify equations visually with `pdf.render_pages` on page 12.]

按键

                   BAT

                         10K/NC
                                                KEY

                                    图 5     KEY 按键

 按键连接方式如图 5 所示， 可识别长按键和短按键操作

 当按键 PIN 不通过 10 电阻上拉到 BAT 时:
      按键持续时间长于 60ms，但小于 2s， 即为短按动作，短按会打开电量显示灯和升压输出。
      按键持续时间长于 2s， 即为长按动作， 长按会开启或者关闭照明 LED。
      小于 60ms 的按键动作不会有任何响应。

## Page 13 (172 chars, 2 embedded images)

> [Formula glyph warning: custom math symbols may be mangled in plain text; verify equations visually with `pdf.render_pages` on page 13.]

     在 1s 内连续两次短按键，会关闭升压输出、电量显示和照明 LED。

当按键 PIN 通过 10K 电阻上拉到 BAT 时:
 按键持续时间长于 60ms，但小于 2s， 即为短按动作，短按会打开电量显示灯和升压输出。
 按键持续时间长于 2s， 即为长按动作， 长按会开启或者关闭照明 LED。
 小于 60ms 的按键动作不会有任何响应。
 在 1s 内连续两次短按键，系统不做任何反应。

## Page 14 (75 chars, 2 embedded images)

> [Visual/scan page: little or no extractable text. Inspect with `pdf.render_pages` on page 14 (`dpi: 200`, or `region` crop at `dpi: 300`).]

## Page 15 (325 chars, 2 embedded images)

> [Formula glyph warning: custom math symbols may be mangled in plain text; verify equations visually with `pdf.render_pages` on page 15.]

 4 灯模式
放电
              电量 C（%）          D1          D2         D3         D4

                  C≥75%        亮           亮          亮          亮

              50%≤C＜75%        亮           亮          亮          灭

              25%≤C＜50%        亮           亮          灭          灭

              3%≤C＜25%         亮           灭          灭          灭

              0%＜C＜3%        1Hz 闪烁        灭          灭          灭
充电
              电量 C（%）          D1          D2         D3         D4

                   充满          亮           亮          亮          亮

                  75%≤C        亮           亮          亮        0.5Hz 闪烁

              50%≤C＜75%        亮           亮        0.5Hz 闪烁     灭

              25%≤C＜50%        亮         0.5Hz 闪烁     灭          灭

                  C＜25%      0.5Hz 闪烁      灭          灭          灭

    3 灯模式
    三灯显示方式和四灯类似，每颗灯对应的电池电量如下表
                      D1    D2                        D3         D4
             三颗灯     33%   66%                       100%        无
             四颗灯     25%   50%                       75%        100%

    2 灯模式
                        状态      D1           D2
             充电      充电过程    0.5Hz 闪烁        灭
                        充满      亮            灭
             放电      正常放电       灭            亮
                        低电      灭          1Hz 闪烁

    1 灯模式
                        状态        D1
             充电      充电过程     0.5HZ 闪烁
                        充饱         亮
             放电      正常放电          亮
                        低电     1HZ 闪烁

## Page 16 (540 chars, 2 embedded images)

电池内阻设定

  IP5310 可以通过 RSET 引脚设定电池内阻，从而调节 LED 电量显示的均匀特性。RSET 电阻大小和
设定的电池内阻如下表所示。
               RSET 端电阻 Kohm        对应电池设定内阻(mOhm)
               10K                  45
               33K                  67.5
               68K                  90
               100K                 30
               NC                   22.5

手机插入自动检测

  IP5310 自动检测手机插入， 即刻从待机态唤醒，打开升压 5V 给手机充电，省去按键操作，
支持无按键模具方案。

手机充电电流智能识别

  IP5310 集成两路手机充电电流智能识别功能，自动为连接上的手机设备切换 D+和 D-线路连接，使得
手机充电电流适配到最大值，加快手机的充电速度。
  IP5310 支持苹果，三星以及 BC1.2 接口规范的 D+，D-切换。
  支持 D+D-短接的 USB 专用充电端口
  支持 D+应用 2.0V 电压，D-应用 2.7V 电压的苹果 1.0A 充电端口
  支持 D+应用 2.7V 电压，D-应用 2.0V 电压的苹果 2.0A 充电端口
  支持 D+应用 2.7V 电压，D-应用 2.7V 电压的苹果 2.4A 充电端口
  支持 D+应用 1.2V 电压，D-应用 1.2V 电压的三星 2.0A 充电端口

电池类型选择

  IP5310 可以通过 VSET 引脚设定电池类型。当 VSET 悬空时，设定为 4.2V 电池；VSET 接 GND 时，
设定为 4.35V 电池；VSET 接 BAT 时，设定为 4.4V 电池。

## Page 17 (765 chars, 2 embedded images)

电池平台选择

IP5310 可以通过 VTHS 引脚拉高、悬空、接地设定电池曲线，具体对应 IC 内部转灯电压点如下
VTHS         内部转灯阈值                      4.2V 电芯         高压电芯（4.3V 以上）
           4 灯转 3 灯           4.02V                      4.02V
  接 BAT    3 灯转 2 灯           3.9V                       3.84V
           2 灯转 1 灯           3.78V                      3.78V
           4 灯转 3 灯           3.96V                      4.02V
   悬空      3 灯转 2 灯           3.78V                      3.84V
           2 灯转 1 灯           3.6V                       3.66V
           4 灯转 3 灯           3.96V                      4.02V
   接地      3 灯转 2 灯           3.72V                      3.78V
           2 灯转 1 灯           3.6V                       3.6V

NTC 功能

  IP5310 集成 NTC 功能， 可检测电池温度；IP5310 在工作的时候 NTC PIN 输出 20uA 的
电流，同时检测 NTC PIN 脚的电压来判断当前电池的温度。

                                                    HT   VH=0.43V/0.49V
               V=20uA*(R1//RNTC)   NTC
                                                    MT
                                             COMP        VL=0.56V
                                                    LT   VL=1.32V/1.44V
              R1=82K      RNTC=100K
                          B=4100

                                   图 5 电池 NTC 比较
在充电状态下： NTC PIN 检测到电压为 1.32V 时代表电池低温 0 度， 停止对电池充电；
        NTC PIN 检测到电压为 0.56V 时代表电池中温 45 度，充电电流减小一半；
        NTC PIN 检测到电压为 0.49V 时代表电池中温 50 度，停止对电池充电；
在放电状态下：
        NTC PIN 检测到电压为 1.44V 时代表电池低温-10 度，停充对对外放电；
        NTC PIN 检测到电压为 0.43V 时代表电池高温 55 度，停止对对外放电；
如果方案不需要 NTC, 需要把 NTC 引脚接 51K 到 GND. NTC 引脚不能浮空, 否则可能导致充放电异常.

LIGHT 照明

    IP5310 内置 MOS 管， LIGHT PIN 可直接驱动照明 LED，最大驱动电流 30mA。当长按 KEY 键超过
2s 时，可开启或者关闭 LED 照明。当不需要 LIGHT 功能时，将 LIGHT 接到 GND，IP5310 会自动检测到
没有 LIGHT 照明功能。

## Page 18 (431 chars, 2 embedded images)

I2C

  I2C 连接方式

                                                                                                                            BAT

                                                                                                2.2k           2.2k

                                                           L1                                                               SCK

                                                           L2                                                               SDA

                                                           L3                                                               Wake_up

    I2C 模式最高支持 400Kbps，8bit 寄存器地址，8bit 寄存器数据，发送和接收都是高位在前（MSB），
I2C 设备地址：写为 0xEA，读为 0xEB。
例如：
    往 0x05 寄存器写入数据 0x5A

                       SCLK

                       SDA

                                      Slave address 0xEA                           Register address 0x05                      Data 0x5A
                             Start                                   sACK                                      sACK                             sACK
                                                                                                                                                       Stop

                                                                                         I2C WRITE

      从0x05寄存器读回数据

         SCLK

         SDA

                          Slave address 0xEA                    Register address 0x05                  Slave address 0xEB                 Data 0x5A
               Start                               sACK                                  sACK                                 sACK
                                                                                                                                                        mNACK Stop
                                                                                            Restart

                                                                                         I2C Read

  在 I2C 模式下，IP5310 关机时 L3 为低电平，IP5310 开机时 L3 为高电平，可以用 L3 来作为 MCU 的唤
醒控制。使用 IP5310 的 I2C 需要申请定制 I2C 功能的 IC,申请编号 IP5310_I2C。

## Page 19 (425 chars, 2 embedded images)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 19.]

10 典型应用原理图
 IP5310 只需要电感、电容、电阻， 即可实现完整功能的移动电源方案。

                                                                           7         33

                                                                                                           8
                                                                           AGND GND                 KEY
                                                          23                    EPAD                       31
                                                                                                                20R
                                                          24
                                                                  VIN                              LIGHT                            BAT
            VIN
                                                                  VIN                                                 NC
                                                          29                                               5
  Micro-B                        2R                               DMB                               RSET
                                                          30
            GND       10uF                                        DPB
                                                                                                           3                        BAT
                                       DMB和DPB引脚悬空，不                                                VSET              0R/NC
                                10uF   能和输入/输出USB连接
                                                                                                                      0R/NC
                                                          10
                                                                  VBUS
            VOUT                                          12                                                             D4
                                                                  CC1
            DMA                                                                                                         100%
                                                          13
  TYPE-A    DPA                                                   CC2
            GND
                                                                                                                           D3
                          22uF 22uF 22uF 22uF             11
                                                                  VBUSG                                                    75%
                                                          25
                                                                  DMC
                                                          26
                                                                  DPC
                                                                           IP5310                                       D2
                                                                                                                        50%
            VOUT
                                                                                                           2
            DMC                                                                                       L3
 TYPE-A2    DPC    10uF                               19                                                                   D1
                                                                  VOUT                                     32
            GND                                           20                                                               25%
                                                                  VOUT                                L1
                                                          21                                               1
                                                                  VOUT                                L2
                                                          22
                                                                  VOUT                                            0R/NC
                                                          27                                               4
                                                                  DMA                                                             BAT
                                                          28                                        VTHS
                                                                  DPA
                                                                                                                  0R/NC

                                                                                                           6                82K
                                                                                                     NTC

                                                                  BAT     LX LX LX LX LX
                                                                                                                           RNTC
                                                                 9        14   15   16   17   18                           100K

                                                                                                     1UH
                                                                               0R
                                                                                                                                    BAT

                                                               22uF                                              22uF

                                 图 7      AAB 典型应用原理图(4 LED 指示电量)

## Page 20 (640 chars, 2 embedded images)

> [Contains diagram/schematic/package cues: verify wiring, pin positions, and mechanical dimensions visually with `pdf.render_pages` on page 20.]

                                                                                                        7        33

                                                                                                        AGND GND                KEY
                                                                                     23                      EPAD                        31
                                                                                                                                              20R
                                                                                     24
                                                                                             VIN                               LIGHT                              BAT
                    VIN
                                                                                             VIN                                                    NC
                                                                                     29                                                  5
    Micro-B                                             2R                                   DMB                                RSET
                                                                                     30
                    GND              10uF                                                    DPB
                                                                                                                                         3                        BAT
                                                                DMB和DPB引脚悬空，不                                                   VSET                0R/NC
                                                       10uF     能和输入/输出USB连接
                                                                                                                                                    0R/NC
                                                                                     10
                                                                                             VBUS
              VBUS                         PMOS                       PMOS           12                                                                D4
                                                                                             CC1
              DMC         1K                                                                                                                          100%
                                                                                     13
              DPC          10K                                               10k             CC2
                             PNP
                                     1nF 100K                                                                                                            D3
   TYPE-C     CC1                                        2R            1uF           11
                          5.6V
                                                               10uF                          VBUSG                                                       75%
              CC2                          10K
                                                        10uF                         25
              GND                                                                            DMC
                                                                                     26
                                                                                             DPC
                                                                                                      IP5310                                          D2
                                                                                                                                                      50%
                                                                                                                                         2
                                                                                                                                  L3
                                                                                   19                                                                    D1
                                                                                             VOUT                                        32
                                                                                     20                                                                  25%
                                                                                             VOUT                                 L1
                                                                                     21                                                  1
                                                                                             VOUT                                 L2
                 VOUT                                                                22
                                                                                             VOUT                                               0R/NC
                 DMA                                                                 27                                                  4
    TYPE-A                                                                                   DMA                                                                BAT
                 DPA                                                                 28                                         VTHS
                 GND                                           22uF 22uF 22uF 22uF           DPA
                                                                                                                                                 0R/NC

                                                                                                                                         6                82K
                 VOUT                                                                                                            NTC
                  DM
    TYPE-A2       DP               10uF                                                     BAT      LX LX LX LX LX
                 GND                                                                                                                                     RNTC
                                                                                            9        14   15    16   17   18                             100K

                                                                                                                                 1UH
                                                                                                     0R
                                                                                                                                                                  BAT

                                                                                          22uF                                                 22uF

                                                  图 8         AABC 典型应用原理图(4 LED 指示电量)

电感推荐型号
SPM70701R0
                                                                                                                          Heat Rating         Saturation
                                                                                          DC Resistance
                                          Inductance                                                                           Current         Current           Measuring
   DARFON PIN                                                      Tolerance                     (mΩ)
                                                 (uH)                                                                      DC Amp.            DC Amps.            Condition
                                                                                          Typ.          Max.              Idc(A)Max.          Isat(A)Max.
 SPM10101R0MEC
                                                 1.0                  ±20%                3.0             3.3                    18                 36
       N

## Page 21 (6 chars, 4 embedded images)

> [Visual/scan page: little or no extractable text. Inspect with `pdf.render_pages` on page 21 (`dpi: 200`, or `region` crop at `dpi: 300`).]

## Page 22 (664 chars, 2 embedded images)

责任及版权申明
  英集芯科技有限公司有权根据对所提供的产品和服务进行更正、修改、增强、改进或其它更改， 客户

在下订单前应获取最新的相关信息, 并验证这些信息是否完整且是最新的。所有产品的销售都遵循在订单确

认时所提供的销售条款与条件。

   英集芯科技有限公司对应用帮助或客户产品设计不承担任何义务。客户应对其使用英集芯的产品和应

用自行负责。为尽量减小与客户产品和应用相关的风险，客户应提供充分的设计与操作安全验证。

   客户认可并同意，尽管任何应用相关信息或支持仍可能由英集芯提供，但他们将独力负责满足与其产

品及在其应用中使用英集芯产品 相关的所有法律、法规和安全相关要求。客户声明并同意，他们具备制定

与实施安全措施所需的全部专业技术和知识，可预见故障的危险后果、监测故障及其后果、降低有可能造

成人身伤害的故障的发生机率并采取适当的补救措施。客户将全额赔偿因在此类关键应用中使用任何英集

芯产品而对英集芯及其代理造成的任何损失。

   对于英集芯的产品手册或数据表，仅在没有对内容进行任何篡改且带有相关授权、条件、限制和声明

的情况下才允许进行复制。英集芯对此类篡改过的文件不承担任何责任或义务。复制第三方的信息可能需

要服从额外的限制条件。

   英集芯会不定期更新本文档内容，产品实际参数可能因型号或者其他事项不同有所差异，本文档不作

为任何明示或暗示的担保或授权

   在转售英集芯产品时，如果对该产品参数的陈述与英集芯标明的参数相比存在差异或虚假成分，则会

失去相关英集芯产品的所有明示或暗示授权，且这是不正当的、欺诈性商业行为。英集芯对任何此类虚假

陈述均不承担任何责任或义务。
