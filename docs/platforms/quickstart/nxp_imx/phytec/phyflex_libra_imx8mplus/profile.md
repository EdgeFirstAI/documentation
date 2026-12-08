# Profile Pre-Trained Model on the phyFLEX-i.MX 8M Plus Libra

Profiling measures your model's real-world performance on the phyFLEX-i.MX 8M Plus Libra hardware: end-to-end latency, per-stage breakdown, power consumption, and thermal behavior. The [EdgeFirst Profiler](../../../../../profiler/index.md) runs your model against a dataset, scores the predictions for accuracy, and publishes the results to EdgeFirst Studio.

## Prerequisites

- Completed the [phyFLEX-i.MX 8M Plus Libra](setup.md)
- Have edgefirst-profiler installed (see Step 1 below)

## Steps

### 1. Confirm or install the profiler

Check if the profiler is installed:

```sh
edgefirst-profiler --version
```

If not, install it:

```sh
pip install edgefirst-profiler
```

For platform-specific installation paths (containers, native binaries, vendor delegates), see the [installation guide](../../../../../profiler/installation/index.md).

### 2. Launch the profiler terminal UI

```sh
edgefirst-profiler
```

The profiler opens to the **F1 Help** screen showing keybindings and the four main screens. Press **F2** to switch to the Studio screen.

{{ figure("/profiler/assets/tui-help-screen.png", "EdgeFirst Profiler — F1 Help screen on launch") }}

### 3. Sign in to Studio

If you are not already signed in, the **F2 Studio** screen shows the login form. Enter your EdgeFirst Studio credentials.

{{ figure("/profiler/assets/tui-studio-login.png", "F2 Studio — login form") }}

### 4. Select a model to profile

Navigate to select: Sample Project -> Nuts and Bolts -> nuts-n-bolts-modelpack-csp19n-4k-wholeframe -> nuts-n-bolts-modelpack-csp19n-4k-wholeframe-t-1433_quant-u8-i8_smart.tflite

{{ figure("/profiler/assets/tui-sample-project.png", "TUI - Sample Project") }}

{{ figure("/profiler/assets/tui-coffeecup-segmentation.png", "TUI - Nuts and Bolts Experiment") }}

{{ figure("/profiler/assets/tui-mpk-training-session.png", "TUI - ModelPack training session") }}

On the phyFLEX-i.MX 8M Plus Libra, a TFLite model configured to the Neutron delegate will be deployed.

{{ figure("/profiler/assets/tui-tflite-mpk-model.png", "TUI - TFLite Model") }}

### 5. Launch the profiling run

Select "Validate" on the selected model to start profiling and press "Enter" for a default launch. Each artifact is prefixed with a colored indicator showing whether it can be deployed on the phyFLEX-i.MX 8M Plus Libra:

- 🟢 **Green**: Deployable on this target
- 🟠 **Orange**: Conditions not confirmed (runtime/accelerator not detected)  
- 🔴 **Red**: Not deployable on this target

{{ figure("/profiler/assets/tui-launch-validate.png", "F2 Studio — confirming Validate against a model artifact") }}

For more information, see the [Profiler Quick Start](../../../../../profiler/quickstart.md).

### 6. Monitor the profiling dashboard

The F4 dashboard streams iteration-level latency, system metrics, and per-stage timings while the run executes:

{{ figure("/profiler/assets/tui-profiler.png", "EdgeFirst Profiler — F4 dashboard during a run") }}

### 7. Review results

The complete run will provide the validation metrics of the model.

{{ figure("/profiler/assets/tui-mAP-results.png", "Session run metrics showing mAP") }}

## Next steps

- **Deploy the model**: Once you have profiled and validated your model, [deploy it on the phyFLEX-i.MX 8M Plus Libra](deploy.md) to run inference in production
- **Tune performance**: See [Pipelining](../../../../../profiler/concepts/pipelining.md) to customize stage concurrency and [Tiled Inference](../../../../../profiler/concepts/sahi.md) for large images
- **Full profiler guide**: [Profiler Quick Start](../../../../../profiler/quickstart.md) covers all profiler features, including cloud dispatch and headless CLI workflows
    