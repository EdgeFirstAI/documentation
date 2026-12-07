# i.MX 95 Quick Start

{{ figure("../assets/imx95.png", "i.MX 95", "50%") }}

The i.MX 95 configuration is a development-focused platform for building and evaluating vision-based edge AI applications on NXP hardware. This platform is built on the [NXP i.MX 95](https://www.nxp.com/products/processors-and-microcontrollers/arm-processors/i-mx-applications-processors/i-mx-9-applications-processors/i-mx-95-applications-processors:IMX95) application processor, which includes the Neutron NPU for accelerated inference. The [EdgeFirst Perception Middleware](../../../../../perception/index.md) leverages the Neutron delegate to enable real-time edge perception workflows from data capture through deployment.

## System Architecture

The i.MX 95 runs a Linux operating system based on [NXP's BSP](https://www.nxp.com/design/design-center/software/embedded-software/i-mx-software/embedded-linux-for-i-mx-applications-processors:IMXLINUX) and includes the common packages needed for embedded vision and AI development (Python, OpenCV, and related tooling).

Central to the EdgeFirst Platforms is the EdgeFirst Perception Middleware, our collection of applications and libraries used to implement the perception stack. The details of the low-level libraries are covered in the [EdgeFirst Perception Developer Guide](../../../../../perception/index.md); in this Quick Start we focus on the application services and workflow used to build and deploy models on the i.MX 95.

In this Quick Start, you will find instructions for:

1. [Sign Up and Log In to EdgeFirst Studio](studio.md)

2. [Setting up your i.MX 95](setup.md)

    Download the image in [start.edgefirst.ai](https://start.edgefirst.ai/nxp/#imx95-19x19-lpddr5-evk)

    Decompress it with zstd and write it to an SD card or the eMMC with [bmaptool](https://docs.yoctoproject.org/dev-manual/bmaptool.html), [dd](https://manpages.ubuntu.com/manpages/resolute/man1/dd.1.html) or [BalenaEtcher](https://etcher.io/).

    The device node and the boot switch differ per board.

3. [Profiling a pre-trained model on the i.MX 95](profile.md)

    ```
    # edgefirst-profiler login
    # edgefirst-profiler
    ```
    Select a pre-trained model to profile: `Sample Project -> Coffee Cup Segmentation -> MPKcsp19n-seg-coffeecups -> MPKcsp19n-seg-coffeecups-t-1152_quant-u8-i8_smart.imx95.tflite`

4. [Running a pre-trained model on the i.MX 95](deploy.md)

    ```
    # pip3 install edgefirst
    # edgefirst-client login
    # edgefirst-client download-artifact t-1152 MPKcsp19n-seg-coffeecups-t-1152_quant-u8-i8_smart.imx95.tflite
    # edgefirst live --model MPKcsp19n-seg-coffeecups-t-1152_quant-u8-i8_smart.imx95.tflite
    ```

If you have already created an account in EdgeFirst Studio and started creating your own personal project, feel free to skip to step 2 for setting up your i.MX 95.

You can also find the full [MLOPs workflow](mlops/index.md) to explore the dataset to deployment lifecycle for the i.MX 95.
