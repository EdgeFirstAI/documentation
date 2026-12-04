# Verdin i.MX 8M Plus

{{ figure("../assets/verdin-imx8mp.png", "Verdin i.MX 8M Plus", "50%") }}

The Verdin i.MX 8M Plus is a development-focused platform for building and evaluating vision-based edge AI applications on NXP hardware. This platform is built on the [NXP i.MX 8M Plus](https://www.nxp.com/products/i.MX8MPLUS) processor, which includes a 2 TOPS AI accelerator. The [EdgeFirst Perception Middleware](../../../../../perception/index.md) leverages the AI accelerator to enable real-time edge perception workflows from data capture through deployment.

!!! note "Coming Soon"
    Full documentation and quick start guides for the Verdin i.MX 8M Plus are coming soon. For now, please refer to the [i.MX 8M Plus EVK quick start guide](../../nxp/imx8mplus/index.md) for similar platform setup and workflows.

## System Architecture

The Verdin i.MX 8M Plus runs a Linux operating system based on [NXP's BSP](https://www.nxp.com/design/design-center/software/embedded-software/i-mx-software/embedded-linux-for-i-mx-applications-processors:IMXLINUX) and includes the common packages needed for embedded vision and AI development (Python, OpenCV, and related tooling).

Central to the EdgeFirst Platforms is the EdgeFirst Perception Middleware, our collection of applications and libraries used to implement the perception stack. The details of the low-level libraries are covered in the [EdgeFirst Perception Developer Guide](../../../../../perception/index.md).
