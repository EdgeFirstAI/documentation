# MediaTek Genio 700 Quick Start

The [Ezurio Tungsten700 SMARC](https://www.ezurio.com/product/tungsten700-smarc) is a SMARC module built on the [MediaTek Genio 700](https://genio.mediatek.com/genio-700) (MT8390) application processor, which has a Mali-G57 GPU and an MDLA 3.0 NPU for accelerated inference.

## System Architecture

EdgeFirst Yocto for Ezurio runs on the Tungsten700 SMARC. It is built from Ezurio's EZ BSP 5.0.107.1 (MediaTek 26.0, Yocto 5.0 scarthgap) and adds MediaTek's NeuroPilot runtime and TensorFlow Lite with the Neuron delegate, so models run on the NPU. The image has a read-only root filesystem in two slots: an update is a signed SWUpdate package that is written to the slot that is not running, so the previous release stays on the board.

In this Quick Start, you will find instructions for:

1. [Setting up your Tungsten700 SMARC](setup.md)
2. [Running a model on the NPU](npu.md)
