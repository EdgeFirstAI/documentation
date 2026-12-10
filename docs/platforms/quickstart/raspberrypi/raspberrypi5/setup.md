# Raspberry Pi 5 Setup Guide

This guide walks you through setting up a Raspberry Pi 5 with a Hailo accelerator from start to finish.  You can also find the official Raspberry Pi guides for [getting started](https://www.raspberrypi.com/documentation/computers/getting-started.html) and for the [AI Kit and AI HAT+](https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html).  This guide builds on top of the official documentation with a focus on supporting the EdgeFirst pipeline.

!!! info "Hardware Requirements"
    The following hardware is used in these examples.

    * Raspberry Pi 5 (4GB or 8GB)
    * A Hailo accelerator for the Raspberry Pi 5, either:
        * [Raspberry Pi AI Kit](https://www.raspberrypi.com/products/ai-kit/) (M.2 HAT+ with a Hailo-8L, 13 TOPS)
        * [Raspberry Pi AI HAT+](https://www.raspberrypi.com/products/ai-hat/) (Hailo-8L at 13 TOPS or Hailo-8 at 26 TOPS)
    * Official 27W USB-C power supply
    * microSD card, 32GB or larger
    * Raspberry Pi Active Cooler (recommended)
    * Ethernet cable or Wi-Fi network
    * Optional: a [Raspberry Pi camera](https://www.raspberrypi.com/documentation/accessories/camera.html) or USB camera for live inference

!!! note "Which Hailo Do I Have?"
    Models converted for Hailo are **not interchangeable** between Hailo-8L and Hailo-8.  Confirm which accelerator you have, as this selects the `hw_arch` used later in the [Hailo Converter](mlops/conversion/convert_hailo.md).  The [verification step](#verify-the-hailo-accelerator) below prints the device architecture.

## Assemble the Hardware

Follow the official instructions to attach the Hailo accelerator to the Raspberry Pi 5.  The steps differ slightly between the two products.

* [Raspberry Pi AI Kit installation](https://www.raspberrypi.com/documentation/accessories/ai-kit.html#ai-kit-installation)
* [Raspberry Pi AI HAT+ installation](https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html#ai-hat-plus-installation)

!!! warning "Power Off Before Assembly"
    Disconnect the Raspberry Pi from power before attaching the accelerator or connecting the PCIe ribbon cable.

{# TODO screenshot: figure("../assets/rpi5-hardware-assembly.png", "Raspberry Pi 5 with Hailo Accelerator") #}

If you are using a camera, attach it to the Raspberry Pi 5 by following the official instructions to [install a Raspberry Pi camera](https://www.raspberrypi.com/documentation/accessories/camera.html#install-a-raspberry-pi-camera).

## Flash a microSD Card with Raspberry Pi OS

Use [Raspberry Pi Imager](https://www.raspberrypi.com/software/) to flash the **Raspberry Pi OS (64-bit)** image, based on Debian Bookworm or later, to the microSD card.

1. Download and install Raspberry Pi Imager on your PC, then insert the microSD card using an SD card reader

2. Open Raspberry Pi Imager and select **Raspberry Pi 5** as the device

    {# TODO screenshot: figure("../assets/rpi5-imager-device.png", "Raspberry Pi Imager Device Selection") #}

3. Select **Raspberry Pi OS (64-bit)** as the operating system

    {# TODO screenshot: figure("../assets/rpi5-imager-os.png", "Raspberry Pi Imager OS Selection") #}

4. Select the microSD card as the storage device

5. When prompted to apply OS customization settings, choose to edit them and set:

    * Hostname, for example `raspberrypi5`
    * Username and password
    * Wi-Fi network and locale (if not using Ethernet)
    * Enable SSH under the Services tab to allow remote access from your PC

    {# TODO screenshot: figure("../assets/rpi5-imager-customization.png", "Raspberry Pi Imager OS Customisation") #}

6. Click **Write** and wait for the image to be written and verified, which takes a few minutes depending on your machine

    {# TODO screenshot: figure("../assets/rpi5-imager-writing.png", "Raspberry Pi Imager Writing") #}

## Boot the Raspberry Pi 5

1. Insert the microSD card into the Raspberry Pi 5

2. Connect the Ethernet cable (if used), and optionally a monitor, keyboard and mouse

3. Connect the power supply to power on the board

    {# TODO screenshot: figure("../assets/rpi5-connections.png", "Raspberry Pi 5 Physical Connections") #}

4. Wait for the first boot to complete, then connect either from the desktop or over SSH using the hostname and credentials configured in the previous step

    ```shell
    ssh <username>@<hostname>.local
    ```

5. Update the system packages and reboot

    ```shell
    sudo apt update
    sudo apt full-upgrade -y
    sudo reboot
    ```

## Enable PCIe Gen 3

The Hailo accelerator connects to the Raspberry Pi 5 through the PCIe interface.  The Raspberry Pi 5 defaults to PCIe Gen 2 speeds, and enabling Gen 3 is **highly recommended** to achieve the best performance.

1. Open the Raspberry Pi configuration tool

    ```shell
    sudo raspi-config
    ```

2. Select **Advanced Options**, then **PCIe Speed**, and choose **Yes** to enable PCIe Gen 3 mode

    {# TODO screenshot: figure("../assets/rpi5-raspi-config-pcie.png", "raspi-config PCIe Speed") #}

3. Select **Finish** and reboot when prompted

Alternatively, add the following line to `/boot/firmware/config.txt` and reboot.

```ini
dtparam=pciex1_gen=3
```

!!! note "AI HAT+ and M.2 HAT+"
    Both the AI HAT+ and the M.2 HAT+ in the AI Kit are HAT+ boards that the Raspberry Pi 5 detects automatically.  The AI HAT+ is configured for PCIe Gen 3 out of the box.  If the Hailo device is not found after installing the software below, add `dtparam=pciex1` to `/boot/firmware/config.txt` to enable the external PCIe connector and reboot.

## Install the Hailo Software

Raspberry Pi OS provides the `hailo-all` package which installs everything needed to run Hailo accelerated models:

* Hailo kernel device driver and firmware
* HailoRT runtime library and command line tools
* HailoRT Python bindings (`hailo_platform`)
* Hailo TAPPAS post-processing libraries

```shell
sudo apt install hailo-all -y
sudo reboot
```

!!! tip "Keep Versions Consistent"
    The driver, firmware and HailoRT library must be the same version.  Always install them together using `hailo-all`, and avoid mixing them with packages downloaded separately from the Hailo Developer Zone.

### Verify the Hailo Accelerator

After the reboot, confirm that the accelerator is detected and that the HailoRT version is installed.

```shell
$ hailortcli fw-control identify
Executing on device: 0000:01:00.0
Identifying board
Control Protocol Version: 2
Firmware Version: 4.17.0 (release,app,extended context switch buffer)
Logger Version: 0
Board Name: Hailo-8
Device Architecture: HAILO8L
Serial Number: HLDDLBB234500054
Part Number: HM21LB1C2LAE
Product Name: HAILO-8L AI ACC M.2 B+M KEY MODULE EXT TMP
```

{# TODO screenshot: figure("../assets/rpi5-hailortcli-identify.png", "hailortcli fw-control identify") #}

The `Device Architecture` field reports `HAILO8L` for the Hailo-8L (13 TOPS) or `HAILO8` for the Hailo-8 (26 TOPS).  Your firmware version and serial number will differ from the example above.

You can also list the detected devices and check the HailoRT and kernel driver versions.

```shell
hailortcli scan
hailortcli --version
dmesg | grep -i hailo
```

The kernel log should end with a message similar to `Probing: Added board 1e60-2864, /dev/hailo0`.

??? question "The Hailo Device is Not Found"
    * Power off the board and check that the accelerator and PCIe ribbon cable are fully seated and the cable is not damaged.
    * Check that `hailo-all` installed successfully and that the board was rebooted afterwards.
    * Check that the OS is the 64-bit Raspberry Pi OS.  The `hailo-all` package is not available for other operating systems.
    * If the device is intermittently lost under load, remove `dtparam=pciex1_gen=3` from `/boot/firmware/config.txt` and reboot to fall back to PCIe Gen 2.

## Verify the Camera

If you have attached a Raspberry Pi camera, verify that it is working by showing a camera preview for 10 seconds.

```shell
rpicam-hello -t 10s
```

USB cameras can be listed with `v4l2-ctl --list-devices`.

## Setup Python

To run the examples for the [model validation](mlops/validate.md) and [model deployments](deploy.md) in this Quick Start, certain Python dependencies are required.  Recent Raspberry Pi OS releases do not allow installing packages system-wide with `pip`, so use a virtual environment.

1. Install Python pip and virtual environment support

    ```shell
    sudo apt install python3-pip python3-venv -y
    ```

2. Create a Python virtual environment.  The `--system-site-packages` option is required so that the HailoRT Python bindings installed by `hailo-all` are available inside the environment

    ```shell
    python3 -m venv ~/edgefirst-env --system-site-packages
    ```

3. Activate the virtual environment

    ```shell
    source ~/edgefirst-env/bin/activate
    ```

4. Install the EdgeFirst Python packages

    ```shell
    pip install edgefirst edgefirst-profiler
    ```

5. Verify that the HailoRT Python bindings are available

    ```shell
    python3 -c "import hailo_platform; print('HailoRT bindings OK')"
    ```

!!! note
    Activate the virtual environment with the `source` command above each time you open a new terminal.

## Next Steps

Now that you have set up your Raspberry Pi 5 with the Hailo accelerator, you can try [profiling pre-trained models](profile.md) in this target next.
