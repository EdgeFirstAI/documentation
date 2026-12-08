# Deploy Vision Model

!!! note "Work in Progress"
    The instructions on this page may not yet be fully supported. If you encounter any issues, please reach out to us at [support@edgefirst.ai](mailto:support@edgefirst.ai).

    Alternatively, you can find examples for deploying your model in your browser in [EdgeFirst Studio](../../../../../models/deployment/studio.md).

Once you have profiled and validated your model on the phyFLEX-i.MX 8M Plus Libra, you can deploy it to run inference live with the EdgeFirst Live application. This guide walks you through downloading your model from EdgeFirst Studio and running it on the target device.

## Prerequisites

- Completed the [profiling step](profile.md)
- SSH access to your phyFLEX-i.MX 8M Plus Libra device
- Network connectivity between your development machine and the target

## Installation

The EdgeFirst Middleware can be installed on the phyFLEX-i.MX 8M Plus Libra using Python's package manager. SSH into your target device and run:

```bash
pip3 install edgefirst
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
# edgefirst-client login
> EdgeFirst Studio Username ********
> EdgeFirst Studio Password ********
Successfully logged into EdgeFirst Studio as username
Token for https://edgefirst.studio expires at 2026-12-11 20:12:06 UTC
```

Download your model artifact (replace with your [session ID and model filename](../../../../../studio/models.md#training-sessions)):

```bash
# edgefirst-client download-artifact t-1433 nuts-n-bolts-modelpack-csp19n-4k-wholeframe-t-1433_quant-u8-i8_smart.tflite
```

## Run Live Camera Mode

Launch the EdgeFirst Live application with your model:

```bash
edgefirst live --model nuts-n-bolts-modelpack-csp19n-4k-wholeframe-t-1433_quant-u8-i8_smart.tflite
```

The application will start streaming inference results from the i.MX 95 camera. Access the live view by opening your browser to `https://<device-ip>` (replace `<device-ip>` with your i.MX 95 IP address).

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
