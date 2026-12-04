# Verdin i.MX 95

{{ figure("../assets/verdin-imx95.png", "Verdin i.MX 95", "50%") }}

The Verdin i.MX 95 is a development-focused platform for building and evaluating vision-based edge AI applications on NXP hardware. This platform is built on the [NXP i.MX 95](https://www.nxp.com/products/IMX95) processor, which includes advanced AI acceleration capabilities. The [EdgeFirst Perception Middleware](../../../../../perception/index.md) leverages the AI accelerator to enable real-time edge perception workflows from data capture through deployment.

!!! note "Coming Soon"
    Full documentation and quick start guides for the Verdin i.MX 95 are coming soon. For now, please refer to the [i.MX 95 EVK quick start guide](../../nxp/imx95/index.md) for similar platform setup and workflows.

## System Architecture

The Verdin i.MX 95 runs a Linux operating system based on [NXP's BSP](https://www.nxp.com/design/design-center/software/embedded-software/i-mx-software/embedded-linux-for-i-mx-applications-processors:IMXLINUX) and includes the common packages needed for embedded vision and AI development (Python, OpenCV, and related tooling).

Central to the EdgeFirst Platforms is the EdgeFirst Perception Middleware, our collection of applications and libraries used to implement the perception stack. The details of the low-level libraries are covered in the [EdgeFirst Perception Developer Guide](../../../../../perception/index.md).
