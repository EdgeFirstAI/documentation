# i.MX 8M Plus Quick Start

{{ figure("../assets/imx8mpevk-no-bg.png", "i.MX 8M Plus", "50%") }}

The i.MX 8M Plus configuration is a development-focused platform for building and evaluating vision-based edge AI applications on NXP hardware.  This platform is built on the [NXP i.MX 8M Plus](https://www.nxp.com/products/i.MX8MPLUS) processor, which includes a 2 TOPS AI accelerator.  The [EdgeFirst Perception Middleware](../../../../../perception/index.md) leverages the AI accelerator to enable real-time edge perception workflows from data capture through deployment.

## System Architecture

The i.MX 8M Plus runs a Linux operating system based on [NXP's BSP](https://www.nxp.com/design/design-center/software/embedded-software/i-mx-software/embedded-linux-for-i-mx-applications-processors:IMXLINUX) and includes the common packages needed for embedded vision and AI development (Python, OpenCV, and related tooling).

Central to the EdgeFirst Platforms is the EdgeFirst Perception Middleware, our collection of applications and libraries used to implement the perception stack.  The details of the low-level libraries are covered in the [EdgeFirst Perception Developer Guide](../../../../../perception/index.md); in this Quick Start we focus on the application services and workflow used to build and deploy models on the i.MX 8M Plus.

In this Quick Start, you will find instructions for:

1. [Sign Up and Log In to EdgeFirst Studio](studio.md)

2. [Setting up your i.MX 8M Plus](setup.md)

    Download the image in [start.edgefirst.ai](https://start.edgefirst.ai/nxp/#imx8mpevk).

    Decompress it with zstd and write it to an SD card or the eMMC with [bmaptool](https://docs.yoctoproject.org/dev-manual/bmaptool.html), [dd](https://manpages.ubuntu.com/manpages/resolute/man1/dd.1.html) or [BalenaEtcher](https://etcher.io/).

    The device node and the boot switch differ per board.

3. [Profiling a pre-trained model on the i.MX 8M Plus](profile.md)

    ```
    # edgefirst-profiler login
    # edgefirst-profiler
    ```
    Select a pre-trained model to profile: `Sample Project -> Coffee Cup Segmentation -> MPKcsp19n-seg-coffeecups -> MPKcsp19n-seg-coffeecups-t-1152_quant-u8-i8_smart.tflite`

4. [Running a pre-trained model on the i.MX 8M Plus](deploy.md)

    ```
    # pip3 install edgefirst
    # edgefirst-client login
    # edgefirst-client download-artifact t-1152 MPKcsp19n-seg-coffeecups-t-1152_quant-u8-i8_smart.tflite
    # edgefirst live --model MPKcsp19n-seg-coffeecups-t-1152_quant-u8-i8_smart.tflite
    ```

If you have already created an account in EdgeFirst Studio and started creating your own personal project, feel free to skip to step 2 for setting up your i.MX 8M Plus.

You can also find the full [MLOPs workflow](mlops/index.md) to explore the dataset to deployment lifecycle for the i.MX 8M Plus.
