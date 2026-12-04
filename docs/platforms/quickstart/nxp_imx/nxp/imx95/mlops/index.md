# Full MLOps Workflow: i.MX 95

This guide walks through the complete machine learning operations workflow on the NXP i.MX 95, from project creation through model deployment. Each step builds on the previous one, taking you from preparing your data all the way to running inference on the target hardware with the Neutron NPU accelerator.

## Workflow Overview

```mermaid
graph LR
    A["1. Create Project"] --> B["2. Copy Dataset"]
    B --> C["3. Train Model"]
    C --> D["4. Convert Model"]
    D --> E["5. Validate on Target"]
    E --> F["6. Deploy Model"]
    
    style A fill:#e1f5ff
    style B fill:#e1f5ff
    style C fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#c8e6c9
```

## Steps

### 1. [Create Your Project](project.md)

Start by creating a new EdgeFirst Studio project where you'll manage your dataset, training sessions, and models.

**Time:** ~2 minutes

### 2. [Copy a Sample Dataset](copy_dataset.md)

Copy one of EdgeFirst's public datasets into your project. This gives you a pre-annotated dataset ready for training.

**Time:** ~5 minutes

**Available datasets:**
- Coffee Cup Segmentation (1,152 images)
- Playing Cards Detection
- BDD100K (driving scenes)
- COCO People Segmentation

### 3. [Train Your Model](train.md)

Create a training session in EdgeFirst Studio using the Ultralytics framework. Train on your i.MX 95 dataset to build a model optimized for your use case.

**Time:** 10-30 minutes depending on dataset size

**Outputs:**
- Trained model weights
- Training metrics and charts
- Multiple model format options

### 4. [Convert Your Model](conversions/index.md)

Quantize and optimize your trained model for the i.MX 95 hardware with Neutron NPU support:

- **[Neutron NPU Conversion](conversions/convert_neutron.md)** — Recommended for maximum performance. Leverages the i.MX 95 Neutron delegate for optimized inference.
- **[Kinara ARA-2 Conversion](conversions/convert_kinara.md)** — If you have an Ara240 DNPU accelerator, convert to DVM format for optimal performance.

**Time:** 2-5 minutes

### 5. [Validate on Target Hardware](validate.md)

Deploy your converted model to the i.MX 95 and measure real-world performance using the EdgeFirst Profiler:

- End-to-end latency (mean, P95, P99)
- Per-stage timing breakdown
- System metrics (CPU/GPU/NPU utilization, power, temperature)
- Accuracy metrics (mAP, Dice, etc.)

**Time:** 5-15 minutes

### 6. [Deploy Your Model](deploy.md)

Once validated, deploy your model to run live inference on the i.MX 95:

- Install the EdgeFirst runtime
- Download your model from Studio
- Launch live camera inference with Neutron NPU acceleration
- Record MCAP data for retraining

**Time:** ~5 minutes to first live inference

## Tips & Best Practices

- **Dataset Quality** — Validation accuracy depends heavily on your training dataset. Include samples captured with your target camera and lighting conditions.
- **Model Selection** — Start with smaller models if inference speed is critical. The profiler shows exact latency numbers on your hardware before deployment.
- **Neutron Optimization** — The i.MX 95 Neutron NPU provides significant performance gains. Use the profiler to verify NPU utilization during validation.
- **Iterative Improvement** — Use MCAP recordings from live deployment to identify failure cases and retrain.
- **Power Efficiency** — Monitor the profiler's power metrics during validation to optimize model complexity vs. power budget.

## Troubleshooting

**Training takes too long?**
- Reduce dataset size or image resolution in training config
- Use a smaller model variant

**Validation metrics are poor?**
- Ensure your training dataset includes representative samples from your deployment environment
- Retrain with augmentation enabled
- Try a larger model

**Live inference times out?**
- Verify network connectivity between i.MX 95 and EdgeFirst Studio
- Check camera is properly initialized
- Review the [platform setup](../setup.md) guide

**Neutron NPU not being utilized?**
- Verify your model was converted with Neutron optimization enabled
- Check EdgeFirst runtime version supports your model format
- Review Neutron delegate settings in the runtime configuration

## Next Steps

- Explore [EdgeFirst Studio documentation](../../../../../../studio/index.md) for advanced training options
- Read the [Perception Developer Guide](../../../../../../perception/dev/index.md) for custom inference code
- Review [Profiler documentation](../../../../../../profiler/index.md) for performance tuning
- Consult [i.MX 95 Neutron NPU Guide](../../../../../../configuration/neutron_npu_optimization.md) for advanced optimization
