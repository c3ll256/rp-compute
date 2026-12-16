# Zero 2 W Slim S2 电源监控

仅用于带 U1、R1 和 GPIO7 按键输入的 S2。监控程序每 0.5 秒轮询电量计和外电状态，服务输出可供状态栏使用的百分比、端电压、供电来源和按键状态。树莓派物理 18 脚为 BCM24，外电供电时为高。26 脚为 BCM7，KEY 与地接常开无源按键，低有效。开机压住的按键先释放才生效。按住三秒请求关机。系统停止后仍有静态耗电，收纳时断开电池。按键不能切断供电或从断电状态开机。

## 主机准备

在 Raspberry Pi OS 中启用 I²C，使用下列启动配置。合并到现有配置时仅保留一个 SPI0 片选配置。显示使用高有效 CE0，空闲低，禁用第二片选以释放 BCM7。屏幕程序还需按面板要求维持 COM 翻转和 DISP 时序。先用示波器检查复位、启动、关机全过程。早期引脚状态由硬件下拉维持。

```ini
dtparam=i2c_arm=on
gpio=8=op,dl
dtoverlay=spi0-1cs-inverted,cs0_pin=8,no_miso
```

重启后安装 Python 3 的 smbus2 与 gpiod 2.x。先在本目录执行 `python3 slim_power.py` 观察输出。缺少自动关机开关时只报告状态。Raspberry Pi 的设备树型号、I²C-1 和 gpiochip0 必须正确。避免与同地址的内核驱动同时使用。

## 校准后启用

服务在进入预警、低电关机或电池模式下读数失效状态时，尝试通过 wall 通知允许接收广播的登录终端。没有登录终端时可读取状态文件或服务日志。屏幕应用可读状态文件自行显示，安装监控服务不会改写屏幕内容。

用限流电源模拟电池，实测外电切换和低电关机。首次接入电池时检查极性与电量计寄存器，满电和放电末段对照万用表。默认 15% 或 3.60 V 预警，10% 或 3.50 V 持续五秒请求关机，3.40 V 以下以两个连续样本快速触发。以整机最大负载测量从预警到掉电的余量。若不能覆盖系统关机时长，应提高触发电压。电量曲线与电芯相关，替换电池后重新校准。通信失败输出故障并撤销低电计时，需另行处理故障。默认服务关闭电量计休眠以保持读数更新。外电选中时停用自动低电关机，长按仍有效。

确认平台、读数和关机时间合格后，按以下步骤启用自动关机。

```sh
sudo install -D -m 0755 slim_power.py /usr/local/lib/slim-power/slim_power.py
sudo install -m 0644 slim-power.service /etc/systemd/system/slim-power.service
sudo systemctl daemon-reload
sudo systemctl enable --now slim-power.service
cat /run/slim-power/status.json
```

[单片选配置](https://github.com/raspberrypi/firmware/blob/master/boot/overlays/README) · [电量计寄存器](https://datasheet.lcsc.com/datasheet/pdf/6ea2434b9fcbd476e93afe7bcb1f53c0.pdf?productCode=C2682616) · [电源选择状态](https://www.ti.com/lit/ds/symlink/tps2121.pdf#page=21)
