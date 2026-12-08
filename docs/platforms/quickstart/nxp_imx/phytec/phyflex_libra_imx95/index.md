# phyFLEX-i.MX 95 Libra Quick Start

{{ figure("../assets/phytec_imx95-libra.png", "phyFLEX-i.MX 95 Libra", "50%") }}

The phyFLEX-i.MX 95 Libra is a development-focused platform for building and evaluating vision-based edge AI applications on NXP hardware using PHYTEC's i.MX 95 development kit. This platform is built on the [NXP i.MX 95](https://www.nxp.com/products/processors-and-microcontrollers/arm-processors/i-mx-applications-processors/i-mx-9-applications-processors/i-mx-95-applications-processors:IMX95) application processor, which includes the Neutron NPU for accelerated inference. The [EdgeFirst Perception Middleware](../../../../../perception/index.md) and EdgeFirst Studio workflow support training, conversion, validation, and deployment of vision models for this target.

## System Architecture

The phyFLEX-i.MX 95 Libra runs a Linux environment based on [PHYTEC's Yocto BSP](https://phytec.github.io/doc-bsp-yocto/bsp/imx9/imx95-fpsc/alpha2.html), including the common packages needed for embedded vision and AI development such as Python, GStreamer, camera tooling, and related multimedia libraries. In the current workflow, the platform is used both as a target for on-device model validation and as a development kit for capturing videos and images from attached cameras.

Central to the EdgeFirst platform workflow is [EdgeFirst Studio](../../../../../studio/index.md) for dataset management, annotation, training, and validation, together with the [EdgeFirst Perception Middleware](../../../../../perception/index.md) for deployment-oriented edge workflows. On the phyFLEX-i.MX 95 Libra, this enables a practical pipeline from camera capture, to dataset import and annotation, to model training, Neutron conversion, and deployment on target hardware.

In this Quick Start, you will find instructions for:

1. [Sign Up and Log In to EdgeFirst Studio](studio.md)

2. [Setting up your phyFLEX-i.MX 95 Libra](setup.md)

    Download the image in [start.edgefirst.ai](https://start.edgefirst.ai/phytec/#imx95-phyflex-libra-rdk-2).

    Install it with partup, which writes the A/B layout the OTA switch needs. Otherwise, compressed images with `.wic.xz` file extensions can be flashed using `xzcat` in a Linux machine. The eMMC device node and the boot switch differ per board.

3. [Profiling a pre-trained model on the phyFLEX-i.MX 95 Libra](profile.md)

    ```
    # edgefirst-profiler login
    # edgefirst-profiler
    ```
    Select a pre-trained model to profile: `Sample Project -> Nuts and Bolts -> nuts-n-bolts-modelpack-csp19n-4k-wholeframe -> nuts-n-bolts-modelpack-csp19n-4k-wholeframe-t-1433_quant-u8-i8_smart.tflite

4. [Running a pre-trained model on the phyFLEX-i.MX 95 Libra](deploy.md)

    ```
    # pip3 install edgefirst
    # edgefirst-client login
    # edgefirst-client download-artifact t-1433 nuts-n-bolts-modelpack-csp19n-4k-wholeframe-t-1433_quant-u8-i8_smart.tflite
    # edgefirst live --model nuts-n-bolts-modelpack-csp19n-4k-wholeframe-t-1433_quant-u8-i8_smart.tflite
    ```

If you have already created an account in EdgeFirst Studio and started creating your own personal project, feel free to skip to step 2 for setting up your phyFLEX-i.MX 95 Libra.

You can also find the full [MLOPs workflow](mlops/index.md) to explore the dataset to deployment lifecycle for the phyFLEX-i.MX 95 Libra.
