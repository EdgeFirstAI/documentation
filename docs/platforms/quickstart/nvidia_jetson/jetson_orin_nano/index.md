# NVIDIA Jetson Orin Nano Quick Start

{{ figure("../assets/jetsonorin.png", "Jetson Orin", "50%") }}

The NVIDIA Jetson Orin Nano is a compact, low-power computing module designed for running AI workloads directly on embedded devices.  Built on NVIDIA’s Ampere GPU architecture, it delivers significantly higher performance than earlier Jetson Nano platforms while maintaining efficiency suitable for edge deployments.  The Jetson Orin Nano supports the EdgeFirst pipeline from model training to running real-time vision inference at the edge.

## System Architecture

The Jetson Orin Nano runs a Linux-based environment built around NVIDIA JetPack, which packages the core Jetson software stack for development and deployment.  JetPack provides CUDA, cuDNN, TensorRT, multimedia APIs, and platform libraries used to accelerate AI inference and vision pipelines on-device.  Alongside common tooling such as Python and OpenCV, this ecosystem enables streamlined model optimization, hardware-accelerated runtime execution, and reproducible edge AI deployment workflows on Jetson hardware.

In this Quick Start, you will find instructions for:

1. [Sign Up and Log In to EdgeFirst Studio](studio.md)
2. [Setting up your Jetson Orin](setup.md)

    Download [Jetpack v6.2.1](https://developer.nvidia.com/downloads/embedded/L4T/r36_Release_v4.4/jp62-r1-orin-nano-sd-card-image.zip) and write the image to an SD card using [BalenaEtcher](https://etcher.io/).

3. [Profiling a pre-trained model on the Jetson Orin](profile.md)

    ```
    # edgefirst-profiler login
    # edgefirst-profiler
    ```
    Select a pre-trained model to profile: `Sample Project -> Coffee Cup Segmentation -> MPKcsp19n-seg-coffeecups -> MPKcsp19n-seg-coffeecups-t-1152.fp16.engine`    

4. [Running a pre-trained model on the Jetson Orin](deploy.md)

    ```
    # pip3 install edgefirst
    # edgefirst-client login
    # edgefirst-client download-artifact t-1152 MPKcsp19n-seg-coffeecups-t-1152.fp16.engine
    # edgefirst live --model MPKcsp19n-seg-coffeecups-t-1152.fp16.engine
    ```

If you have already created an account in EdgeFirst Studio and started creating your own personal project, feel free to skip to step 2 for setting up your Jetson Orin.

You can also find the full [MLOPs workflow](mlops/index.md) to explore the dataset to deployment lifecycle for the Jetson Orin.
