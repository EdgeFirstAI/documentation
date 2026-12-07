# i.MX 95 Setup Guide

In this page you will find instructions to setup the i.MX 95 from start to finish. For the official instructions to setup the i.MX 95, refer to the [Getting Started Guide from NXP](https://www.nxp.com/document/guide/getting-started-with-the-i-mx-95-19-mm-x-19-mm-evk-board:GS-IMX95LPD5EVK-19).

## Requirements

1. i.MX 95 Evaluation Kit (EVK) - 19mm x 19mm board with SOM and baseboard
2. Power supply: **AC/DC adapter, 12V / 13.33A** (included with EVK)
3. USB cables:
   - **2x USB Type-C cables** (included with EVK, 1M length)
   - One for debug UART connection (J31)
   - One for flashing via UUU (J8/USB1)
4. HDMI display connection:
   - Standard HDMI Cable
   - **IMX-MIPI-HDMI adapter board** (must be purchased separately)
   - Connects to J14 MIPI connector on EVK
5. Monitor, Mouse, and Keyboard
6. Ethernet cable (for EdgeFirst-specific features; optional for basic NXP setup)
7. [MIPI CSI-2 Camera](https://www.nxp.com/design/design-center/software/embedded-software/i-mx-software/embedded-linux-for-i-mx-applications-processors:IMXLINUX) compatible with i.MX 95
8. SSH and SCP clients ([OpenSSH](https://www.openssh.com/), [PuTTY](https://www.chiark.greenend.org.uk/~sgtatham/putty/latest.html), etc.) to SSH into the EVK

!!! note "Pre-Loaded eMMC"
    The i.MX 95 EVK comes with a Linux BSP pre-programmed in eMMC. You can boot directly from eMMC without flashing, or optionally flash an SD card for custom images.

## Getting Started with Pre-Loaded eMMC (Recommended)

The i.MX 95 EVK includes a pre-flashed Linux image in eMMC that is ready to boot immediately.

1. **Connect the Debug UART Cable**

    Connect one of the supplied USB Type-C cables to the debug UART port (J31) on the EVK, then connect the other end to your host computer.

    Four UART connections will appear on your host:
    - First port: M33 core
    - Second port: M7 core
    - Third port: A55 core (application processor)
    - Fourth port: M33 core (secondary)

2. **Connect the HDMI Display (Optional)**

    To use the graphical interface, you must connect an **IMX-MIPI-HDMI adapter board** (purchased separately) to the MIPI connector (J14). Then connect an HDMI display to the adapter board.

    {{ figure("../assets/imx95-mipi-hdmi-adapter.jpg", "IMX-MIPI-HDMI Adapter Connection") }}

3. **Connect Power Supply**

    Connect the **12V/13.33A AC/DC power adapter** to the power connector (J5) on the EVK. The board will automatically boot from eMMC.

    {{ figure("../assets/imx95-connections.jpg", "i.MX 95 Power Connection") }}

4. **Boot and Access the System**

    You can connect to your i.MX 95 via USB debug UART or via SSH over Ethernet (if connected).

    === "Debug UART (Recommended for Initial Setup)"

        Use a terminal application to connect to the third UART port (A55 core) with settings:
        - Baud rate: 115200
        - Data bits: 8
        - Stop bits: 1
        - Parity: None
        - Flow control: None

        You should see boot messages in the terminal. Wait for the Linux prompt to appear.

        {{ figure("../assets/imx95-COM-PuTTY-terminal.jpg", "Debug UART Terminal") }}

        Log in with the default credentials (refer to your NXP documentation for current defaults).

        ```shell
        # ip address
        1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
            link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
            inet 127.0.0.1/8 scope host lo
            valid_lft forever preferred_lft forever
            inet6 ::1/128 scope host noprefixroute
            valid_lft forever preferred_lft forever
        2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc mq state UP group default qlen 1000
            link/ether 00:04:9f:07:3c:71 brd ff:ff:ff:ff:ff:ff
            inet 10.10.40.220/21 metric 10 brd 10.10.47.255 scope global dynamic eth0
            valid_lft 27175sec preferred_lft 27175sec
            inet6 fe80::204:9fff:fe07:3c71/64 scope link proto kernel_ll
            valid_lft forever preferred_lft forever
        ```

    === "SSH over Ethernet"

        If you've connected an Ethernet cable and obtained an IP address:

        ```shell
        $ ssh root@10.10.40.220
        ```

        Replace the IP address with the one displayed in your system.

## Optional: Flash a Custom Image to SD Card

!!! note "When to Flash SD Card"
    Only flash an SD card if you want to use a custom Linux image or test a modified BSP. For standard use, the pre-loaded eMMC is sufficient.

### Boot Configuration for SD Card

To boot from SD card instead of eMMC, configure the boot switches (SW7) as follows:

| Boot Mode             | SW7-1 | SW7-2 | SW7-3 | SW7-4 |
| --------------------- | ----- | ----- | ----- | ----- |
| Serial downloader     | x     | 0     | 0     | 1     |
| **USDHC2 4-bit SD3.0** | **x** | **0** | **1** | **1** |
| USDHC1 8-bit eMMC 5.1 | x     | 0     | 1     | 0     |
| FlexSPI serial NOR    | x     | 1     | 0     | 0     |

**Legend:** 1 = ON, 0 = OFF, x = Don't care

{{ figure("../assets/imx95_DIP_BOOT.jpg", "i.MX 95 Boot Switch Configuration (SW7)") }}

### Flashing Method 1: Using NXP UUU (Recommended)

The Universal Update Utility (UUU) is NXP's official flashing tool and is the recommended method.

1. Download the latest Linux BSP image for i.MX 95 from [start.edgefirst.ai](https://start.edgefirst.ai/nxp/#imx95) or the [official NXP release](https://www.nxp.com/design/design-center/software/embedded-software/i-mx-software/embedded-linux-for-i-mx-applications-processors:IMXLINUX).

2. Download UUU from the [NXP MFG Tools GitHub page](https://github.com/NXPmicro/mfgtools/releases).

3. Set the board to Serial Download Mode (SDP):
   - Configure boot switches (SW7): SW7-1=x, SW7-2=0, SW7-3=0, SW7-4=1
   - Unplug the power adapter

4. Connect the USB1 port (J8) to your host computer using the second USB Type-C cable.

5. Power on the board and run UUU:

    === "Linux"

        ```bash
        $ chmod a+x uuu
        $ sudo ./uuu -b sd_all to imx-image-full-imx95evk.wic.zst
        ```

    === "Windows"

        ```cmd
        .\uuu.exe -b sd_all to imx-image-full-imx95evk.wic.zst
        ```

6. When flashing completes, power off the board.

7. Configure boot switches for SD card boot:
   - Set SW7: SW7-1=x, SW7-2=0, SW7-3=1, SW7-4=1

8. Power on the board to boot from the SD card.

### Flashing Method 2: Using balenaEtcher (Alternative)

If you prefer a graphical tool, you can use balenaEtcher, though UUU is the official method.

1. Download the Linux BSP image (extract .zst to .wic if needed) from [start.edgefirst.ai](https://start.edgefirst.ai/nxp/#imx95).

    {{ figure("../assets/imx95_bsp_link.jpg", "i.MX 95 BSP Download") }}

2. Download and install [balenaEtcher](https://etcher.balena.io/).

3. Insert an SD card into your host computer's reader.

4. Open balenaEtcher and select:
   - Image: The extracted .wic file
   - Target: Your SD card
   - Click "Flash!"

    {{ figure("../assets/imx95-balena-etcher.jpg", "balenaEtcher Interface") }}

5. Wait for flashing to complete (~5-10 minutes).

    {{ figure("../assets/imx95-flashing.jpg", "Flashing in Progress") }}

6. Once complete, eject the SD card and insert it into the EVK.

    {{ figure("../assets/imx95-completed-flash.jpg", "Flashing Complete") }}

7. Configure boot switches for SD card boot (see table above).

8. Power on the board.

## System Configuration

<div class="grid cards" markdown>

- :material-database-cog: **SD Card Partition**

    ---

    If you notice that in `df -h` the memory partition is not using the full capacity of the SD card used, you can [resize this partition](../../../../configuration/resize_sdcard_partition.md) to the maximum capacity.

- :material-speedometer: **CPU Performance Scaling**

    ---

    You can set the CPU performance by visiting the page [CPU Performance Scaling](../../../../configuration/performance_scaling.md).

- :material-cpu-64-bit: **Neutron NPU Optimization**

    ---

    For optimal inference performance using the Neutron NPU accelerator, refer to the [Neutron NPU Optimization Guide](../../../../../models/conversion/neutron.md).

- :material-lan-connect: **Network Configuration**

    ---

    For setting up Ethernet, WiFi, or static IP configuration on your i.MX 95, see the [Network Setup Guide](../../../../networking/networking.md).

</div>

## Next Steps

Now that you have set up your i.MX 95, you can try one of the following:

- [Copy a Sample Dataset](mlops/copy_dataset.md) to get started with the MLOps workflow
- [Profile a Pre-trained Model](profile.md) to benchmark on your hardware
- Explore the [Full MLOps Workflow](mlops/index.md) for complete training and deployment

## Troubleshooting

**Board won't power on**
- Verify the 12V/13.33A power adapter is connected to J5
- Check that the adapter is plugged into power

**No boot output on debug UART**
- Verify the USB Type-C cable is connected to J31 (not J8)
- Try a different UART port in your terminal application
- Ensure baud rate is set to 115200

**Can't flash SD card with UUU**
- Verify the board is in Serial Download Mode (SDP) with correct boot switch settings
- Ensure USB cable is connected to J8 (USB1), not J31
- Try reconnecting the USB cable or restarting UUU

**SD card boot not working**
- Double-check boot switch settings match the table above
- Verify SD card was flashed completely (no interrupted writes)
- Try the pre-loaded eMMC as a fallback
