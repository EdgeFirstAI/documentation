# Record a Dataset

Before recording, open Settings from the Menu on the Web UI and confirm:

- **Service Status**: "Enable" and "Start" are **On** for the camera service, see [Service Status](../../../../configuration/service_status.md)
- **MCAP Settings**: "Storage Location" is set to `/media/DATA` if recording to the SD card, see [Recorder Settings](../../../../configuration/mcap_recording.md#storage-location)

{% include-markdown "discrete/datasets/recording_mcap_on_device.md" heading-offset=0 %}

{% include-markdown "discrete/datasets/downloading_mcap_from_device.md" %}

## Next Steps

Now that you have recorded an MCAP, the next step in the Maivin Quick Start guide is to [upload the MCAP to EdgeFirst Studio](upload.md) to begin building your dataset using this MCAP.  If you download it to your local machine, you may also use [Foxglove](../../../../../perception/data_collection/foxglove.md) to view the dataset.
