# Full MLOps Workflow: phyFLEX Libra i.MX 95

This guide walks through the complete machine learning operations workflow on the PHYTEC phyFLEX Libra i.MX 95 platform, from dataset capture through model deployment. Each step builds on the previous one, taking you from recording camera data all the way to running optimized inference on the Neutron NPU.

## Workflow Overview

```mermaid
graph LR
    A["1. Capture Data"] --> B["2. Import to Studio"]
    B --> C["3. Annotate Dataset"]
    C --> D["4. Train Model"]
    D --> E["5. Convert for Neutron"]
    E --> F["6. Validate & Deploy"]
    
    style A fill:#e1f5ff
    style B fill:#e1f5ff
    style C fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#c8e6c9
```

## Steps

### 1. [Capture Data on the Board](capture.md)

Record camera data directly on your phyFLEX Libra i.MX 95 using GStreamer and the onboard camera capture tools.

**Time:** ~10-30 minutes depending on dataset size

**Output:**
- MP4 video or JPEG image captures with timestamp metadata
- Ready for import to EdgeFirst Studio

**Capture Methods:**
- Video capture using GStreamer for video propagation auto-annotation
- Image capture for single-frame datasets

### 2. [Import to EdgeFirst Studio](import.md)

Upload your captured datasets to EdgeFirst Studio for centralized management and annotation.

**Time:** 5-15 minutes depending on file size and network speed

**Features:**
- Organize captures by session and date
- Preview video/sensor data
- Link to annotation workflow

### 3. [Annotate Your Dataset](annotate.md)

Use EdgeFirst Studio's annotation tools to label objects, segments, or other features in your captured data.

**Time:** Varies (30 minutes to several hours depending on dataset size and complexity)

**Annotation Types:**
- Bounding boxes (detection)
- Segmentation masks
- Keypoints
- Instance segmentation

### 4. [Train Your Model](train.md)

Create a training session in EdgeFirst Studio using your annotated dataset. Train with the Ultralytics framework optimized for Neutron NPU.

**Time:** 10-30 minutes depending on dataset size

**Outputs:**
- Trained model weights
- Training metrics and validation curves
- Multiple model format options (PyTorch, ONNX, TFLite)

### 5. [Convert for Neutron NPU](convert_neutron.md)

Optimize and quantize your trained model specifically for the i.MX 95 Neutron NPU accelerator.

**Time:** 2-5 minutes

**Conversion Steps:**
- Quantization (INT8 or mixed precision)
- Neutron delegate optimization
- Model validation for compatibility
- Deployment package generation

### 6. [Validate & Deploy](validate.md)

Deploy your optimized model back to the phyFLEX Libra i.MX 95 and validate performance on real hardware.

**Time:** 5-15 minutes

**Validation Metrics:**
- End-to-end latency
- NPU utilization and efficiency
- System power consumption
- Accuracy metrics (mAP, Dice, etc.)
- Real-time performance benchmarks

## Tips & Best Practices

- **Capture Quality** — Record your data with the target camera, lighting, and environmental conditions you'll deploy in. This ensures your model generalizes well.
- **Annotation Consistency** — Use consistent labeling guidelines across your dataset to improve training accuracy. Use EdgerFirst's assisted annotation features to speed up the process.
- **Dataset Balance** — Ensure your dataset includes sufficient examples of edge cases and failure modes. The more representative your training data, the better your model will perform.
- **Iterative Improvement** — Use the validation metrics to identify weak areas. Retrain with additional data from failure cases to continuously improve.
- **Neutron Optimization** — The Neutron NPU provides significant performance gains. Use the conversion tools to maximize inference speed and energy efficiency.
- **On-Device Retraining** — Use MCAP recordings from deployment to identify drift and retrain your model with real-world data.

## Workflow Variations

### Quick Start: Use Pre-Annotated Sample Dataset
If you want to get started quickly without capturing your own data:
1. Skip steps 1-3
2. Use one of EdgeFirst's public datasets
3. Start with step 4 (Training)

### Advanced: Custom Dataset Collection
For production deployments:
1. Collect diverse data with multiple cameras/sensors
2. Create comprehensive annotations
3. Split into train/validation/test sets
4. Implement data quality checks
5. Set up automated retraining pipelines

## Troubleshooting

**Capture produces no data**
- Verify camera is properly connected and enabled
- Check storage space (ensure sufficient eMMC or SD card space)
- Review capture logs for errors

**Import to Studio fails**
- Verify network connectivity
- Check file format compatibility (MCAP, MP4, etc.)
- Ensure Studio account has storage quota
- Try uploading a smaller test file first

**Training accuracy is poor**
- Review annotation quality (look for mislabeled samples)
- Ensure dataset is representative of deployment environment
- Try different model architectures or augmentation settings
- Increase dataset size with more samples

**Neutron conversion fails**
- Verify model architecture is Neutron-compatible
- Check quantization settings and bit-width
- Ensure TensorFlow/ONNX version compatibility
- Review conversion logs for specific error messages

**Deployment latency is high**
- Verify Neutron delegate is being used (check logs)
- Check NPU utilization metrics
- Try reducing model size or resolution
- Profile with the validation tools to identify bottlenecks

## Next Steps

- Explore [EdgeFirst Studio documentation](../../../../../../studio/index.md) for advanced training options
- Read the [Perception Developer Guide](../../../../../../perception/dev/index.md) for custom inference code
- Review [Profiler documentation](../../../../../../profiler/index.md) for performance tuning
- Consult [i.MX 95 Neutron NPU Guide](../../../../../../models/conversion/neutron.md) for advanced optimization
