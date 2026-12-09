# Full MLOps Workflow: NVIDIA Jetson Orin Nano

This guide walks through the complete machine learning operations workflow for the NVIDIA Jetson Orin Nano, from creating a project in EdgeFirst Studio through deploying an optimized TensorRT model on the device. Each step builds on the previous one.

!!! note "Prerequisites"
    Before starting, make sure you have [signed up for EdgeFirst Studio](../studio.md) and [set up your Jetson Orin](../setup.md).

## Workflow Overview

```mermaid
graph LR
    A["1. Create Project"] --> B["2. Copy Dataset"]
    B --> C["3. Train Model"]
    C --> D["4. Convert to TensorRT"]
    D --> E["5. Validate Model"]
    E --> F["6. Deploy Model"]

    style A fill:#e1f5ff
    style B fill:#e1f5ff
    style C fill:#fff3e0
    style D fill:#f3e5f5
    style E fill:#c8e6c9
    style F fill:#c8e6c9
```

## Steps

### 1. [Create a Project](project.md)

Create your own project in EdgeFirst Studio to organize datasets, training sessions, and models.

### 2. [Copy a Sample Dataset](copy_dataset.md)

Copy a read-only sample dataset into your project so you can train on it.

!!! note "Data Capture from Jetson Orin"
    Direct data capture from the Jetson Orin using MCAP recordings and the EdgeFirst middleware is coming soon. For now, use sample datasets to get started with training.

### 3. [Train a Vision Model](train.md)

Create a vision training session in EdgeFirst Studio using your dataset. Once training completes, the session provides the trained model artifacts, including the ONNX model.

### 4. [Convert ONNX to TensorRT](convert_tensorrt.md)

Convert the trained ONNX model to a TensorRT engine for the Jetson Orin. The converted TensorRT model is roughly **1.3x faster** than ONNX with the TensorRT execution provider. This step is recommended but optional; you can deploy the ONNX model directly.

### 5. [Validate the Model](validate.md)

Validate the accuracy and performance of the model on the Jetson Orin itself to confirm it meets your requirements on real hardware.

### 6. [Deploy the Model](deploy.md)

Run the validated model on the Jetson Orin for real-time inference.

## Workflow Variations

- **Skip TensorRT conversion** — Deploy the ONNX model directly by going from step 3 to step 5.
- **Already have a project** — Skip step 1 and start from step 2 using an existing project.
- **Just want to try a model** — Use the [Quick Start](../index.md) to profile and run a pre-trained model without training.

## Next Steps

- Explore the [EdgeFirst Studio documentation](../../../../../studio/index.md) for advanced training options
- Read the [TensorRT Converter](../../../../../models/conversion/tensorrt.md) reference for conversion options
- Review the [Profiler documentation](../../../../../profiler/index.md) for performance tuning
