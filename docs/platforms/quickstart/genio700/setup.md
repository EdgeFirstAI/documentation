# Tungsten700 SMARC Setup Guide

This guide walks you through installing EdgeFirst Yocto for Ezurio on the Tungsten700 SMARC and updating it. The [EdgeFirst Yocto for Ezurio Tungsten README](https://github.com/EdgeFirstAI/yocto/tree/edgefirst-ezurio-5.0.107.1) has the full details, including how to build the image yourself.

The releases are published at [repo.edgefirst.ai/ezurio/](https://repo.edgefirst.ai/ezurio/). The newest one is named in `latest.json`:

```shell
curl -s https://repo.edgefirst.ai/ezurio/mt8390-tungsten-smarc/latest.json
```

Its `swu` entry gives the URL and the SHA-256 of the SWUpdate package (`.swu`) that you install.

## Install EdgeFirst

The Tungsten700 SMARC does not boot from an SD card. It is installed by booting Ezurio's rescue system over USB into RAM and installing the `.swu` from there with `fw_update`.

!!! warning "Data Loss"
    Installing from the rescue system erases the whole eMMC, including the persistent partition.

1. On a Linux host, install `fastboot` and MediaTek's `genio-bootrom` tool. On Debian or Ubuntu:

    ```shell
    sudo apt install fastboot
    pip install genio-tools
    ```

    On Fedora, `fastboot` is in the `android-tools` package. On other distributions, use `fastboot` from Google's [SDK Platform-Tools](https://developer.android.com/tools/releases/platform-tools).

2. Download Ezurio's rescue bundle for the board, `image-summitsom-rescue-initramfs-mt8390-tungsten-smarc-summit-5.0.107.1.tar.bz2`, from the [EZ BSP 5.0.107.1 release](https://github.com/Ezurio/EZ-BSP-Yocto-Release-Packages/releases/tag/SUMMIT-REL-5.0.107.1), and unpack it.

3. Download the `.swu` named in `latest.json` and check it against the SHA-256 given there.

4. Power the board off and set the SW1 switch on the module to ON, which starts it in USB download mode. Connect the host to the board's USB-C port (J25), run the bundle's `mtk-ram.sh` and power the board on when the script asks. The rescue system boots with a console on the serial header (115200 baud) and a USB network link to the host.

5. Copy the `.swu` to the board and install it:

    ```shell
    scp edgefirst-yocto-ezurio-mt8390-tungsten-smarc-<version>.swu root@<board>:/tmp/
    ssh root@<board> fw_update -v /tmp/edgefirst-yocto-ezurio-mt8390-tungsten-smarc-<version>.swu
    ```

6. When it reports success, power the board off, set SW1 back to OFF and power it on.

## Connect to the device

The board gets its address on the Ethernet port from DHCP. Log in as `root`; Ezurio's images ship with the password `summit`:

```shell
ssh root@<board>
grep -E '^(PRETTY_NAME|EDGEFIRST_VERSION)' /etc/os-release
```

Change the password with `passwd` on any board that is reachable from a network you do not control.

## Update EdgeFirst

A board that runs EdgeFirst updates in place. `fw_update` writes the slot that is not running, makes it the boot slot and reboots:

```shell
ssh root@<board> fw_update -v https://repo.edgefirst.ai/ezurio/mt8390-tungsten-smarc/<version>/edgefirst-yocto-ezurio-mt8390-tungsten-smarc-<version>.swu
```

The board only accepts packages signed by EdgeFirst. An update keeps root's home directory, including `~/.ssh/authorized_keys`, and the SSH host key; other changes to the root filesystem, such as edits to `/etc`, are reset.

## Next Steps

Now that you have set up your Tungsten700 SMARC, you can [run a model on the NPU](npu.md).
