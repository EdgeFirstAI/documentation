# Deploy Pre-Trained Model on the i.MX 8M Plus

!!! note "Work in Progress"
    The instructions on this page may not yet be fully supported. If you encounter any issues, please reach out to us at [support@edgefirst.ai](mailto:support@edgefirst.ai).

    Alternatively, you can find examples for deploying your model in your browser in [EdgeFirst Studio](../../../../../models/deployment/studio.md).

Once you have profiled and validated your model on the i.MX 8M Plus, you can deploy it to run inference live with the EdgeFirst Live application. This guide walks you through downloading your model from EdgeFirst Studio and running it on the target device.

## Prerequisites

- Completed the [profiling step](profile.md)
- SSH access to your i.MX 8M Plus device
- Network connectivity between your development machine and the target

## Installation

The EdgeFirst Middleware can be installed on the i.MX 8M Plus using Python's package manager. SSH into your target device and run:

```bash
pip3 install edgefirst
```

Example output:

```
root@imx8mpevk:~# pip3 install edgefirst
Collecting edgefirst
  Downloading edgefirst-1.0.1-py3-none-manylinux_2_17_aarch64.manylinux2014_aarch64.whl.metadata (177 bytes)
Downloading edgefirst-1.0.1-py3-none-manylinux_2_17_aarch64.manylinux2014_aarch64.whl (44.7 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 44.7/44.7 MB 7.1 MB/s  0:00:06
Installing collected packages: edgefirst
Successfully installed edgefirst-1.0.1
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Alternatively, use a Python virtual environment to isolate dependencies:

```bash
pip3 install virtualenv
python3 -m virtualenv venv
source venv/bin/activate
pip3 install edgefirst
```

## Download Your Model

Sign in to EdgeFirst Studio and download your trained model artifact:

```bash
root@imx8mpevk:~# edgefirst-client login
> EdgeFirst Studio Username ********
> EdgeFirst Studio Password ********
Successfully logged into EdgeFirst Studio as username
Token for https://edgefirst.studio expires at 2026-12-11 20:12:06 UTC
```

Download your model artifact (replace with your [session ID and model filename](../../../../../studio/models.md#training-sessions)):

```bash
root@imx8mpevk:~# edgefirst-client download-artifact t-1152 MPKcsp19n-seg-coffeecups-t-1152_quant-u8-i8_smart.tflite
```

## Run Live Camera Mode

Launch the EdgeFirst Live application with your model:

```bash
edgefirst live --model MPKcsp19n-seg-coffeecups-t-1152_quant-u8-i8_smart.tflite
```

The application will start streaming inference results from the i.MX 8M Plus camera. Access the live view by opening your browser to `https://<device-ip>` (replace `<device-ip>` with your i.MX 8M Plus IP address).

{{ figure("../../../../../models/assets/deployment/evk-live.png", "EdgeFirst Live Mode on EVK") }}

!!! note "Camera Device"
    By default, the live mode uses the camera at `/dev/video3`. If your camera is on a different device entry, use the `--camera /dev/videoX` parameter to select the correct camera.

## Record Data for Retraining

You can record MCAP data directly from the live view to improve your model. Click the recorder controls button in the top-right of the web interface to start recording:

{{ figure("../../../../../models/assets/deployment/evk-recorder-controls.png", "MCAP Recorder Controls") }}

Download the MCAP file and upload it to EdgeFirst Studio through the [Snapshot Dashboard](../../../../../studio/snapshots.md#upload-from-mcap-file) to annotate and retrain your model.

## Next Steps

- Explore [MLOps workflows](mlops/index.md) for the complete dataset-to-deployment lifecycle
- See the [EdgeFirst Perception Developer Guide](../../../../../perception/dev/examples/model.md) for examples querying model outputs using Rust or Python
- Deploy on other platforms using the [launcher documentation](../../../../../models/deployment/launcher.md)
