# i.MX 95 Setup Guide

In this page you will find instructions to setup the i.MX 95 from start to finish. For the official instructions to setup the i.MX 95, refer to the [Getting Started Guide from NXP](https://www.nxp.com/document/guide/getting-started-with-the-i-mx-95:GS-IMX95).

## Requirements

1. i.MX 95 Evaluation Kit (EVK)
2. USB-C power cable and supply (5V/3A minimum)
3. Ethernet cable connected to live network connection
4. [MIPI CSI-2 Camera](https://www.nxp.com/design/design-center/software/embedded-software/i-mx-software/embedded-linux-for-i-mx-applications-processors:IMXLINUX) compatible with i.MX 95
5. SSH and SCP clients ([OpenSSH](https://www.openssh.com/), [PuTTY](https://www.chiark.greenend.org.uk/~sgtatham/putty/latest.html), etc.) to SSH into the EVK
6. If connecting to EVK via USB serial

    * USB Micro B Cable
    * Standard HDMI Cable
    * Monitor
    * Mouse and Keyboard
    * Recommendation: USB Port Hub

## Flash a microSD card with NXP Yocto BSP

!!! note "BSP Size"
    The size of the BSP installed ~15GB.

1. You can find our BSP for the i.MX 95 in [start.edgefirst.ai](https://start.edgefirst.ai/nxp/#imx95). If a release has not yet been announced, you can install any of the previous releases also in [start.edgefirst.ai](https://start.edgefirst.ai/yocto/nxp/). Otherwise, download the "i.MX 95 EVK" BSP found under "Supported Platforms/Demo Images" in the [official release provided by NXP](https://www.nxp.com/design/design-center/software/embedded-software/i-mx-software/embedded-linux-for-i-mx-applications-processors:IMXLINUX).

    {{ figure("../assets/imx95_bsp_link.jpg", "i.MX 95 BSP Download") }}

    If you choose to install the official BSP provided by NXP, you will need an NXP account to install this BSP. Enter your credentials or create an account.

    {{ figure("../assets/nxp_account_login.jpg", "NXP Account Login") }}

    Once authenticated, accept the license agreement as shown.

    {{ figure("../assets/nxp_bsp_license_agreement.jpg", "NXP License Agreement") }}

2. The BSP should start downloading to your PC as a compressed file. Note that you may need to first extract the compressed file (.zip, .zst) into a .wic file before proceeding to the flash process.

    {{ figure("../assets/imx95_bsp_download_progress.jpg", "BSP Download Progress") }}

3. Use [balenaEtcher](https://etcher.balena.io/) to flash the SD card using an SD card reader connected to your PC. Select the extracted .wic or .iso file and select the SD card for the storage. Once selected, click "Flash!" to start.

    {{ figure("../assets/imx95-balena-etcher.jpg", "balenaEtcher") }}

4. Wait for the application to complete flashing ~5-10 mins depending on your machine

    {{ figure("../assets/imx95-flashing.jpg", "balenaEtcher Flashing") }}

5. Once completed, a complete status should appear. Proceed to the next steps to boot the board with the image flashed

    {{ figure("../assets/imx95-completed-flash.jpg", "Completed Flashing") }}

## Boot the i.MX 95 with the NXP BSP

!!! note "Safety Precautions"
    As a safety precaution, ensure the Power Switch is turned OFF when connecting and disconnecting wires from the EVK.

1. In order to boot from the SD card, the BOOT mode needs to be set properly. Set the **BOOT MODE** DIP switches (SW3) on the EVK to the SD boot configuration as shown in the [Getting Started Guide from NXP](https://www.nxp.com/document/guide/getting-started-with-the-i-mx-95:GS-IMX95).

    {{ figure("../assets/imx95_DIP_BOOT.jpg", "DIP Switches Configuration") }}

2. Insert the microSD card into the MicroSD card slot of the board

    {{ figure("../assets/imx95-insert-sdcard.jpg", "Insert Micro SD Card") }}

3. Insert the 5V power supply to the Type C port (J2). Next connect the board to your network by attaching an ethernet cable to the Gigabit Ethernet port (J3). Attach the MIPI CSI-2 Camera to the MIPI CSI Camera port.

    {{ figure("../assets/imx95-connections.jpg", "i.MX 95 Physical Connections") }}

    You can connect to your i.MX 95 either by connecting a mouse and keyboard, and monitor to the device; or via PuTTY - Debug Port.

    === "Mouse and Keyboard, and Monitor"

        Connect the monitor using a standard HDMI cable to the HDMI Port. We recommend using a USB Port Hub to attach both the keyboard and mouse at the same time to the USB Type A port.
        
        Power ON the EVK by switching the power switch.

        You should now see the system boot on the monitor. Access the terminal of the EVK and enter the command.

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

        {{ figure("../assets/imx95-weston-terminal.jpg", "Weston Terminal") }}

        The IP address of the EVK will be shown next to "inet". In this case, it is `10.10.40.220`.

        Now that you have the IP address of the EVK, you can [SSH](../../../../networking/ssh.md) to the EVK from any host connected to the same network as the EVK.

        ```shell
        $ ssh root@10.10.40.220
        ```

    === "PuTTY - Debug Port"

        You can connect to the EVK from your PC using [PuTTY](https://www.chiark.greenend.org.uk/~sgtatham/putty/latest.html).
        
        Download PuTTY on your PC, by following the instructions in the link provided.

        Connect a USB cable from your PC to the USB Micro B Debug Port (J1) on the EVK.

        Power ON the EVK by switching the power switch.

        Open "Device Manager" in your PC and under "Ports (COM & LPT)" take a note of the list of available serial ports on your PC.

        {{ figure("../assets/imx95-device-manager-ports.jpg", "Device Manager") }}

        The serial ports on this setup are (COM6, COM7, COM8, COM9).

        Open PuTTY on your PC and under "Session", select the connection type to "Serial", specify the serial line to one of the COM ports listed, and change the BAUD rate "Speed" to 115200. Once the settings are set, click "Open" on the bottom right to open the connection.

        {{ figure("../assets/imx95-PuTTY-Configuration.jpg", "PuTTY Configuration") }}

        This should open a terminal window. If the connection is successful, output will appear in the terminal. If nothing is displayed, try the other listed COM ports until the connection works. In some cases, you may need to press **Enter** on your keyboard to initiate the display.

        A successful connection will show "imx95login: " on the terminal. Enter "root" to login to the device.

        {{ figure("../assets/imx95-COM-PuTTY-terminal.jpg", "PuTTY Terminal") }}

        Once logged in, enter the command `ip address`.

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

        {{ figure("../assets/imx95-successful-PuTTY-connection.jpg", "IP Address") }}

        The IP address of the EVK will be shown next to "inet". In this case, it is `10.10.40.220`.

        Now that you have the IP address of the EVK, you can [SSH](../../../../networking/ssh.md) to the EVK from any host connected to the same network as the EVK.

        ```shell
        $ ssh root@10.10.40.220
        ```

<div class="grid cards" markdown>

- :material-database-cog: **SD Card Partition**

    ---

    If you notice that in `df -h` the memory partition is not using the full capacity of the SD card used, you can [resize this partition](../../../../configuration/resize_sdcard_partition.md) to the maximum capacity.

- :material-speedometer: **CPU Performance Scaling**

    ---

    You can set the CPU performance by visiting the page [CPU Performance Scaling](../../../../configuration/performance_scaling.md).

- :material-cpu-64-bit: **Neutron NPU Optimization**

    ---

    For optimal inference performance using the Neutron NPU, refer to the [Neutron NPU Optimization Guide](../../../../configuration/neutron_npu_optimization.md).

</div>

## Next Steps

Now that you have set up your i.MX 95, you can try [profiling pre-trained models](profile.md) in this target next.
