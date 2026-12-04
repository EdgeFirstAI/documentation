# Maivin Quick Start

{{ figure("../assets/maivin-2.png", "Maivin", "50%") }}

The Maivin configuration is a vision-only platform that provides a vision-based perception stack for use in harsh environments, providing an IP66/67 waterproof enclosure and connectors.  The Maivin platform is built on the [NXP i.MX 8M Plus](https://www.nxp.com/products/i.MX8MPLUS) processor which includes a 2 TOPS AI accelerator.  The [EdgeFirst Perception Middleware](../../../../../perception/index.md) leverages the AI-accelerator enabling this vision sensor to be deployed in the field to deliver real-time edge perception applications.

## System Overview

The Maivin runs a Linux operating system based on Toradex's [Torizon OS 7](https://www.toradex.com/torizon), we refer to the operating system as Torizon for Maivin.  The operating system packages include common libraries and tools you would expect to find on a typical embedded Linux operating system focused on computer vision and AI (Python, OpenCV, GStreamer, etc...) along with the Docker container engine for user applications.  Refer to the [Release Notes](../../../../software/release_notes.md) for the versions included in the current release and to [Software Updates](../../../../software/updates.md) for keeping the platform up to date.

Central to the EdgeFirst Platforms is the EdgeFirst Perception Middleware, what we call our collection of applications and libraries used in the implementation of the perception stack.  On the Maivin these applications run natively as systemd services with direct access to the ISP, NPU, and video codec hardware.  The camera, model, IMU, GPS, and web services are pre-configured and running at first boot, while the radar, LiDAR, fusion, and recording services are installed but only enabled when required.  The details of the low-level libraries are covered in the [EdgeFirst Perception Developer Guide](../../../../../perception/dev/index.md), for this document we focus on describing the application services and how they fit together to deliver the perception middleware.

In this Quick Start, you will find instructions for:

1. [Sign Up and Log In to EdgeFirst Studio](studio.md)
2. [Create your project in EdgeFirst Studio](project.md)
3. [Setting up your Maivin](setup.md)
4. [Visiting the Maivin's Web UI](webui.md)
5. [Recording an MCAP using the Maivin](record.md)
6. [Uploading the MCAP to EdgeFirst Studio](upload.md)
7. [Restoring an MCAP into a Dataset](restore.md)
8. [Annotating the Dataset](annotate.md)
9. [Split and Tag the Restored Dataset for Training](split.md)
10. [Training Vision Model](train.md)
11. [Validating Vision Model](validate.md)
12. [Deploying Vision Model](deploy.md)

If you have already created an account in EdgeFirst Studio and started creating your own personal project, feel free to skip to step 3 for setting up your Maivin.

Each page links to the next, so you can also just start with [EdgeFirst Studio](studio.md) and follow the trail through to deployment.  For a tour of the device's main page, see the [Web UI Walkthrough](webui.md).
