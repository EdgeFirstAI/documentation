# Full MLOps Workflow: Raspberry Pi 5

This guide walks through the complete machine learning operations workflow for the Raspberry Pi 5, from copying a dataset into EdgeFirst Studio through deploying an optimized model on the device.  Each step builds on the previous one.

!!! note "Prerequisites"
    Before starting, make sure you have [signed up for EdgeFirst Studio](../studio.md) and [set up your Raspberry Pi 5](../setup.md).

## Workflow Overview

```mermaid
graph LR
    A["1. Copy Dataset"] --> B["2. Train Model"]
    B --> C["3. Convert Model"]
    C --> D["4. Validate Model"]
    D --> E["5. Deploy Model"]

    style A fill:#e1f5ff
    style B fill:#fff3e0
    style C fill:#f3e5f5
    style D fill:#c8e6c9
    style E fill:#c8e6c9
```

## Steps

### 1. [Copy a Sample Dataset](copy_dataset.md)

Copy a read-only sample dataset into your EdgeFirst Studio project so you can train on it.

!!! note "Data Capture from Raspberry Pi"
    Direct data capture from the Raspberry Pi 5 using MCAP recordings and the EdgeFirst middleware is coming soon.  For now, use sample datasets to get started with training.

### 2. [Train a Vision Model](train.md)

Create a vision training session in EdgeFirst Studio using your dataset.  Once training completes, the session provides the trained model artifacts, including the ONNX model.

### 3. [Convert the Model](conversion/index.md)

Quantize the trained model to take advantage of the platform's accelerator.  The conversion depends on your hardware:

| Hardware | Format | Guide |
|----------|--------|-------|
| Hailo-8L (13 TOPS) or Hailo-8 (26 TOPS) | Hailo HEF | [Convert to Hailo](conversion/convert_hailo.md) |
| Raspberry Pi 5 CPU only | Quantized TFLite | [Convert to TFLite](conversion/convert_tflite.md) |

!!! warning "Match the Hailo Architecture"
    Hailo HEF files are not interchangeable between Hailo-8L and Hailo-8.  Select the `hw_arch` that matches the accelerator reported by `hailortcli fw-control identify`.

### 4. [Validate the Model](validate.md)

Validate the accuracy and performance of the converted model on the Raspberry Pi 5 to confirm it meets your requirements on real hardware.

### 5. [Deploy the Model](deploy.md)

Run the validated model on the Raspberry Pi 5 for real-time inference.

## Workflow Variations

- **Already have a dataset** — Skip step 1 and train on a dataset that is already in your project.
- **Just want to try a model** — Use the [Quick Start](../index.md) to profile and run a pre-trained model without training.

## Next Steps

- Explore the [EdgeFirst Studio documentation](../../../../../studio/index.md) for advanced training options
- Read the [Hailo Converter](../../../../../models/conversion/hailo.md) reference for conversion options
- Review the [Profiler documentation](../../../../../profiler/index.md) for performance tuning
