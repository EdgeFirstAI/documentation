# Raspberry Pi 5 Quick Start

{{ figure("../assets/raspberrypi5.png", "Raspberry Pi 5", "50%") }}

The Raspberry Pi 5 configuration is a development-focused platform for building and evaluating vision-based edge AI applications on Raspberry Pi hardware. This platform is based on the Raspberry Pi 5 and can optionally pair with a [Hailo accelerator](https://hailo.ai/) for NPU-accelerated inference. The [EdgeFirst Perception Middleware](../../../../perception/index.md) enables end-to-end edge perception workflows from data capture through deployment.

## System Architecture

The Raspberry Pi 5 runs a Linux operating system and includes the common packages needed for embedded vision and AI development (Python, OpenCV, and related tooling).

Central to the EdgeFirst Platforms is the EdgeFirst Perception Middleware, our collection of applications and libraries used to implement the perception stack. The details of the low-level libraries are covered in the [EdgeFirst Perception Developer Guide](../../../../perception/index.md); in this Quick Start we focus on the application services and workflow used to build and deploy models on the Raspberry Pi 5.

In this Quick Start, you will find instructions for:

1. [Sign Up and Log In to EdgeFirst Studio](studio.md)

2. [Setting up your Raspberry Pi 5 with a Hailo accelerator](setup.md)

3.  [Profiling a pre-trained model on the Raspberry Pi 5](profile.md)

    ```
    # edgefirst-profiler login
    # edgefirst-profiler
    ```
    Select a pre-trained model to profile: `Sample Project -> Coffee Cup Segmentation -> MPKcsp19n-seg-coffeecups -> MPKcsp19n-seg-coffeecups-t-1152.fp32-fast.hailo8l.hef`

4. [Running a pre-trained model on the Raspberry Pi 5](deploy.md)

    ```
    # pip3 install edgefirst
    # edgefirst-client login
    # edgefirst-client download-artifact t-1152 MPKcsp19n-seg-coffeecups-t-1152.fp32-fast.hailo8l.hef
    # edgefirst live --model MPKcsp19n-seg-coffeecups-t-1152.fp32-fast.hailo8l.hef
    ```

If you have already created an account in EdgeFirst Studio and started creating your own personal project, feel free to skip to step 2 for setting up your Raspberry Pi 5.

You can also find the full [MLOPs workflow](mlops/index.md) to explore the dataset to deployment lifecycle for the Raspberry Pi 5.
