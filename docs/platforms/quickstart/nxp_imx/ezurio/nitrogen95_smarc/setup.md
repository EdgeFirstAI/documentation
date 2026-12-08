# Nitrogen95 SMARC Setup Guide

This guide covers the initial setup of the Nitrogen95 SMARC carrier board with i.MX 95 SOM. For the official instructions, refer to the [Quick Start Guide from Ezurio](https://www.ezurio.com/documentation/quick-start-guide-nitrogen95-smarc-evaluation-kit).

## Create SD Card

### Prerequisites

Before creating the SD card, ensure you have `mkfs.vfat` installed:

```bash
sudo apt update && sudo apt install dosfstools
```

Verify the installation:

```bash
which mkfs.vfat
# Output: /usr/sbin/mkfs.vfat
```

### Writing the Image

1. Download the [mksdcard.sh](../assets/mksdcard.sh) script and place it in your working directory.

2. Ensure the firmware image is in the same directory as `mksdcard.sh`. The image filename should follow the pattern `image-summitsom-*.swu` (e.g., `image-summitsom-cmd-imx95-nitrogen-smarc-*.swu`).

3. Identify your SD card device using:

    ```bash
    lsblk  # Find the SD card attached via USB
    ```

4. Run the script with your SD card device (replace `/dev/sdX` with your actual device):

    ```bash
    sudo ./mksdcard.sh /dev/sdX
    ```

    Expected output:

    ```
    [Creating SD card image...]
    [Partitioning /dev/sdX...]
    Partition #1 contains a vfat signature.
    Partition #3 contains a ext4 signature.
    Partition #5 contains a squashfs signature.
    Partition #6 contains a ext4 signature.
    [Adding SWU file to rootfs_data partition...]
    [Creating "boot" partition...]
    [Creating "swap" partition...]
    [Creating "perm" partition...]
    [Creating "rootfs_a" partition...]
    [Creating "rootfs_data_a" partition...]
    [Waiting for writes to complete ...]
    [Done]
    ```

### Board Configuration

1. Set all dip switches on the carrier board to **Off**.

2. Flip the single dip switch on the SOM to **On**.

3. Insert the SD card into the carrier board.

4. Connect the Serial port on the carrier board to a DB9 to USB adapter for serial interface access from your PC.

5. Apply power to the carrier board.

6. Once the SOM boots into Linux (login: `root`, password: `summit`), navigate to the update directory and run the firmware update:

    ```bash
    cd ../rw
    fw_update -v -m complete image-summitsom-weston-imx95-nitrogen-smarc-*.swu
    ```

    !!! note
        Ensure the firmware image file matches your i.MX 95 variant.

7. After the update completes:
   - Remove power from the carrier board
   - Remove the SD card
   - Flip the dip switch on the SOM back to **Off**

## Tips

### Clearing Previous Partitions

If you need to reuse an SD card, remove any existing partitions first:

```bash
sudo umount /dev/sdX*            # Unmount any mounted partitions
sudo wipefs -a /dev/sdX          # Wipe the partition table
sudo sgdisk --zap-all /dev/sdX
```

### Verifying SD Card Contents

After creating the SD card, verify its structure:

```bash
sudo fdisk -l /dev/sdX
lsblk -f /dev/sdX
```

Expected partitions:

- FAT32 boot partition
- Swap
- Perm
- Extended partition
- Rootfs
- Rootfs_data

### Inspecting Image Contents

To verify the firmware image contents:

```bash
cpio -it < image-summitsom-cmd-imx95-nitrogen-smarc-*.swu | head -50
```

Expected files:

- `flash.bin`
- `fitImage`
- `*.verity`
- `*.verity.scr.bin`

### Troubleshooting mksdcard.sh

If `mksdcard.sh` fails on older versions of `sfdisk` (use Ubuntu 24 or later), manually apply this patch to the script.

Replace this section:

```bash
printf '%sM,%sM,0xc,*\\n,%sM,S\\n,%sM,L\\n%sM,-,Ex\\n,%sM,L\\n,%s,L\\n' \
       "${FS_OFFSET}" "${BOOT_SIZE}" "${SWAP_SIZE}" "${PERM_SIZE}" \
       "${EXT_OFFS}" "${ROOTFS_SIZE}" "${ROOTFS_DATA_SIZE}" | \
       /usr/sbin/sfdisk -q -W always "${TARGET}" 2> /dev/null
```

With this updated version:

```bash
{
    echo "label: dos"
    printf '%sM,%sM,c,*\\n' "${FS_OFFSET}" "${BOOT_SIZE}"
    printf ',%sM,S\\n' "${SWAP_SIZE}"
    printf ',%sM,L\\n' "${PERM_SIZE}"
    printf '%sM,-,E\\n' "${EXT_OFFS}"
    printf ',%sM,L\\n' "${ROOTFS_SIZE}"
    printf ',%s,L\\n' "${ROOTFS_DATA_SIZE}"
} | /usr/sbin/sfdisk -q -W always "${TARGET}"
```

